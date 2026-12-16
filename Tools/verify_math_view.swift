// Optional Mac layout test for this locally generated, offline manuscript preview.
// Compile with swiftc. Arguments: HTML path, output directory, width, on|off, IDs.
// Run from the repository root on the output of Tools/math_reader.py only.
// The legacy framework is used only as an in-memory layout engine. No server.
import Foundation
import WebKit
import AppKit

let a=CommandLine.arguments
precondition(a.count >= 5)
let root=URL(fileURLWithPath:a[2],isDirectory:true)
let width=Int(a[3])!
let live=a[4]=="on"
let source=try String(contentsOfFile:a[1],encoding:.utf8)
precondition(source.contains("default-src 'none'") && source.contains("Primorial Theory"))
precondition(!source.contains("src=\"http") && !source.contains("src=\"file:"))
let expected = try String(contentsOfFile:"Tools/primorial_tensor.js",encoding:.utf8)
precondition(source.components(separatedBy:"<script").count == 2)
precondition(source.contains("<script>"+expected+"</script>"))
precondition(a.dropFirst(5).allSatisfy{ !$0.contains("/") && !$0.isEmpty })
_ = NSApplication.shared
let web = WebView(frame:NSRect(x:0,y:0,width:width,height:800))
web.preferences.isJavaScriptEnabled = live
web.mainFrame.loadHTMLString(source,baseURL:nil)
let end=Date().addingTimeInterval(6)
repeat {RunLoop.main.run(until:Date().addingTimeInterval(0.06))} while web.isLoading && Date()<end
precondition(!web.isLoading)
let doc = web.mainFrame.domDocument!
let view = web.mainFrame.frameView.documentView!
view.layoutSubtreeIfNeeded()
func evalText(_ expression:String)->String {
  return web.stringByEvaluatingJavaScript(from:expression) ?? ""
}
let mathCount = source.components(separatedBy:"<math ").count-1
precondition(mathCount>0 && doc.getElementsByTagName("math").length == mathCount)
precondition(Int(view.bounds.width)==width)
let stem = "\(width)-\(a[4])"
print(stem,"document",view.bounds,"formulas",doc.getElementsByTagName("math").length)
if live {
  let data=evalText("""
    JSON.stringify((()=>{
      const list=s=>Array.from(document.querySelectorAll(s));
      const spill=s=>list(s).filter(e=>e.scrollWidth-e.clientWidth>2)
        .map(e=>[e.id || e.parentNode.id || e.querySelector('annotation')?.textContent.slice(0,20) || e.localName, e.scrollWidth, e.clientWidth]);
      let labels=list('.pt-number');
      let links=list('a[href^="#"]');
      let out={width:document.documentElement.scrollWidth,
        overflow:spill('article,section,p,table,figure,figcaption,.fw-inspect,.pt-number,.pt-links'),
        scrolling:spill('.pt-scroll,.scroll,.pt-drawing'),
        missingImages:list('img').filter(i=>!i.complete||!i.naturalWidth).length,
        invisibleMath:list('math').filter(m=>!m.getBoundingClientRect().width || !m.getBoundingClientRect().height).length,
        links:links.length, broken:links.filter(e=>!document.getElementById(e.hash.slice(1))).length,
        hiddenLabels:labels.filter(e=>!e.getBoundingClientRect().width || !e.getBoundingClientRect().height).length,
        labels:labels.length, sums: list('#CH08-eq-25 mo').filter(x=>x.textContent=='∑').map(e=>e.getBoundingClientRect().width)};
      const el=x=>document.getElementById('fw-'+x);
      el('11').click(); out.eleven=el('total').textContent;
      el('13').click(); out.thirteen=el('total').textContent;
      el('end').click(); out.seam=el('current').textContent;
      el('mirror').click(); out.reflection=el('current').textContent;
      el('middle').click(); out.midpoint=el('current').textContent;
      let zoom=document.querySelector('.pt-zoom');
      let img=document.querySelector('.pt-reading img');
      let w=img.getBoundingClientRect().width;
      zoom.click();out.enlarged=img.getBoundingClientRect().width>w;
      zoom.click();
      return out;
    })())
    """)
  print(data)
  let result=try JSONSerialization.jsonObject(with:Data(data.utf8)) as! [String:Any]
  precondition(result["width"] as? Int == width)
  for key in ["overflow","scrolling"] {precondition((result[key] as! [Any]).isEmpty)}
  for key in ["missingImages","invisibleMath","broken","hiddenLabels"] {precondition(result[key] as? Int == 0)}
  precondition(result["labels"] as? Int == 20 && result["links"] as? Int == 52)
  let sums=result["sums"] as! [Double]
  precondition(sums.count==2 && sums.allSatisfy{ $0>0 })
  precondition(result["eleven"] as? String == "6,240 coprime to 2,310")
  precondition(result["thirteen"] as? String == "5,760 coprime to 30,030")
  precondition(result["seam"] as? String == "30,030" && result["reflection"] as? String == "0")
  precondition(result["midpoint"] as? String == "15,015")
  if width < 750 {precondition(result["enlarged"] as? Bool == true)}
  try data.write(to:root.appendingPathComponent(stem+".json"),atomically:true,encoding:.utf8)
}
for id in a.dropFirst(5) {
    let elem=doc.getElementById(id)!
    var y=Int(elem.offsetTop)
    var parent = elem.offsetParent
    while let p=parent {y+=Int(p.offsetTop);parent=p.offsetParent}
    let h = min(Int(view.bounds.height),id=="contents" ? 965 : min(1150,max(375,Int(elem.offsetHeight)+130)))
    let rect=NSRect(x:0,y:max(0,min(Int(view.bounds.height)-h,y-63)),width:width,height:h)
    let rep=view.bitmapImageRepForCachingDisplay(in:rect)!
    view.cacheDisplay(in:rect,to:rep)
    try rep.representation(using:.png,properties:[:])!.write(to:root.appendingPathComponent(stem+"-"+id+".png"))
}
