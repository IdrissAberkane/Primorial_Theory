// Local WebKit check for the proof reader. Run from the manuscript root.
// swiftc -module-cache-path /tmp/proof-cache Tools/verify_proof_view.swift -o /tmp/proof-view
// /tmp/proof-view HTML OUTPUT_DIRECTORY WIDTH on|off [ELEMENT_ID ...]
// Use "-" for OUTPUT_DIRECTORY to inspect without saving snapshots or measurements.
import AppKit
import Foundation
import WebKit

func require(_ test: Bool, _ why: String) {
    if !test {
        FileHandle.standardError.write(Data(("FAIL | " + why + "\n").utf8))
        exit(1)
    }
}
let a = CommandLine.arguments
require(a.count >= 5, "Expected HTML, output directory, width, on|off, optional IDs")
let root = URL(fileURLWithPath:a[2], isDirectory:true)
let save = a[2] != "-"
let width = Int(a[3]) ?? 0
require(width > 0 && ["on","off"].contains(a[4]), "Invalid size or scripting mode")
let live = a[4] == "on"
let stem = "\(width)-\(a[4])"
let html = try String(contentsOfFile:a[1], encoding:.utf8)
let expected = try String(contentsOfFile:"Tools/primorial_tensor.js", encoding:.utf8)
require(html.contains("default-src 'none'") && html.contains("Primorial Theory"), "Wrong reader")
require(!html.contains("src=\"http") && !html.contains("src=\"file:"), "External source")
require(html.components(separatedBy:"<script").count == 2 &&
        html.contains("<script>"+expected+"</script>"), "Unexpected script")
require(a.dropFirst(5).allSatisfy{ !$0.contains("/") && !$0.isEmpty }, "Invalid snapshot name")
let body = html.components(separatedBy:"<body").last!.components(separatedBy:"<script")[0]
func count(_ tag: String) -> Int {
    let re = try! NSRegularExpression(pattern:"<" + tag + "(?=[\\s>])")
    return re.numberOfMatches(in:body, range:NSRange(body.startIndex..., in:body))
}
_ = NSApplication.shared
let web = WebView(frame:NSRect(x:0,y:0,width:width,height:800))
web.preferences.isJavaScriptEnabled = live
web.mainFrame.loadHTMLString(html,baseURL:nil)
let end = Date().addingTimeInterval(30)
repeat { RunLoop.main.run(until:Date().addingTimeInterval(0.06)) } while web.isLoading && Date()<end
require(!web.isLoading, "WebKit did not finish")
let doc = web.mainFrame.domDocument!
let view = web.mainFrame.frameView.documentView!
view.layoutSubtreeIfNeeded()
func evalText(_ expression: String) -> String {
    web.stringByEvaluatingJavaScript(from:expression) ?? ""
}
func insideWidth(_ state: String) {
    let w = Int(doc.documentElement.scrollWidth)
    require(w <= width+1 && Int(view.bounds.width) <= width+1, "\(state) page width \(w) at \(width)")
}
for tag in ["math","img","details","a"] {
    let n = count(tag)
    require(doc.getElementsByTagName(tag).length == n, "Source and DOM differ for \(tag)")
}
let anchors = doc.getElementsByTagName("a")!
var links = 0
for i in 0..<anchors.length {
    guard let el = anchors.item(i) as? DOMElement, el.hasAttribute("href") else { continue }
    let href = el.getAttribute("href") ?? ""
    let id = String(href.dropFirst()).removingPercentEncoding ?? ""
    require(href.hasPrefix("#") && !id.isEmpty && doc.getElementById(id) != nil, "Broken link \(href)")
    links += 1
}
print(stem,"document",view.bounds,"formulas",count("math"),"links",links,
      "figures",count("img"),"disclosures",count("details"))
insideWidth("initial")
if live {
    // Capture the default state first. Closed contents have no geometry.
    let first = evalText("""
      JSON.stringify((()=>{
        const ds=Array.from(document.querySelectorAll('details'));
        const visible=m=>m.getBoundingClientRect().width && m.getBoundingClientRect().height;
        const concealed=m=>{
          for(let d=m.closest('details');d;d=d.parentElement.closest('details'))
            if (!d.open && !d.querySelector(':scope > summary')?.contains(m)) return true;
          return false;
        };
        const bad=Array.from(document.querySelectorAll('math')).filter(m=>!concealed(m)&&!visible(m));
        const opened=ds.map(d=>d.open);
        const failed=[];
        ds.forEach((d,i)=>{
          const s=d.querySelector(':scope > summary');
          if (!s) {failed.push(i);return;}
          if(d.open) s.click();
          if(d.open) failed.push(i);
          s.click();
          if(!d.open || !visible(s)) failed.push(i);
        });
        document.querySelectorAll('img').forEach(im=>im.loading='eager');
        return {opened,failed,initialInvisible:bad.length};
      })())
      """)
    guard let prior = try JSONSerialization.jsonObject(with:Data(first.utf8)) as? [String:Any],
          let opened = prior["opened"] as? [Bool] else {require(false,"Invalid trial");exit(1)}
    require(opened.count==count("details") && prior["initialInvisible"] as? Int == 0, "Hidden math "+first)
    require((prior["failed"] as? [Int])?.isEmpty == true, "Disclosure failed to open "+first)
    RunLoop.main.run(until:Date().addingTimeInterval(0.14))
    view.layoutSubtreeIfNeeded()
    let metrics = evalText("""
      JSON.stringify((()=>{
        const list=s=>Array.from(document.querySelectorAll(s));
        const name=e=>e.closest('[id]')?.id||e.localName;
        const hidden=e=>{
          const r=e.getBoundingClientRect(), c=getComputedStyle(e);
          return !r.width||!r.height||c.visibility==='hidden'||c.opacity==='0';
        };
        const spill=list('article,section,p,figure,figcaption,details,summary,pre,div,.pt-number')
          .filter(e=>e.clientWidth>0 && e.scrollWidth-e.clientWidth>2);
        const local=e=>['scroll','auto'].includes(getComputedStyle(e).overflowX);
        const data={
          width:document.documentElement.scrollWidth,
          opened:list('details[open]').length,
          images:list('img').length,
          missingImages:list('img').filter(i=>!i.complete||!i.naturalWidth).map(name),
          invisibleMath:list('math').filter(hidden).map(name),
          hiddenLabels:list('.pt-number').filter(hidden).map(name),
          overflow:spill.filter(e=>!local(e)).map(e=>[name(e),e.scrollWidth,e.clientWidth]),
          scrolling:spill.filter(local).map(name)
        };
        data.runs=[0,7,28,0].map(a=>{
          document.querySelector('label[for="fw-at-'+a+'"]').click();
          const cases=list('.fw-case').filter(e=>!hidden(e));
          if(cases.length!==1) return false;
          const marks=Array.from(cases[0].querySelectorAll('strong')).map(e=>Number(e.textContent));
          return marks.length===6 && marks.every(n=>(n+30-a)%30<6) &&
                 new Set(marks.map(n=>n%6)).size===6 && document.documentElement.scrollWidth===data.width;
        });
        data.projections=[35,55,77,385,35].map(m=>{
          document.querySelector('label[for="mod'+m+'"]').click();
          const panels=list('.pt-panel').filter(e=>!hidden(e));
          return panels.length===1 && panels[0].classList.contains('view'+m);
        });
        data.enlargements=list('.pt-zoom').every(z=>{
          if (hidden(z)) return true;
          const el=z.parentNode.querySelector('.pt-drawing');
          z.click();
          const good=el.scrollWidth>el.clientWidth && local(el);
          z.click();
          return good && el.scrollWidth<=el.clientWidth+1;
        });
        const el=x=>document.getElementById('fw-'+x);
        el('11').click(); data.eleven=el('total').textContent;
        el('13').click(); data.thirteen=el('total').textContent;
        el('end').click(); data.seam=el('current').textContent;
        el('mirror').click(); data.reflection=el('current').textContent;
        el('middle').click(); data.midpoint=el('current').textContent;
        const ds=list('details');
        ds.slice().reverse().forEach(d=>d.querySelector(':scope > summary').click());
        data.stillOpen=ds.filter(d=>d.open).length;
        const initial=\(String(data:try JSONSerialization.data(withJSONObject:opened),encoding:.utf8)!);
        ds.forEach((d,i)=>d.open=initial[i]);
        data.restored=ds.every((d,i)=>d.open===initial[i]);
        return data;
      })())
      """)
    print(metrics)
    if save {try metrics.write(to:root.appendingPathComponent(stem+".json"),atomically:true,encoding:.utf8)}
    let result = try JSONSerialization.jsonObject(with:Data(metrics.utf8)) as! [String:Any]
    require(result["width"] as? Int == width, "Expanded page overflow")
    require(result["runs"] as? [Bool] == Array(repeating:true,count:4),"Rotation table failed")
    require(result["projections"] as? [Bool] == Array(repeating:true,count:5) &&
            result["enlargements"] as? Bool == true, "Projection or enlargement controls")
    require(result["images"] as? Int == count("img"), "Missing image elements")
    require(result["opened"] as? Int == opened.count && result["stillOpen"] as? Int == 0 &&
            result["restored"] as? Bool == true, "Disclosure toggle failed")
    for key in ["missingImages","invisibleMath","hiddenLabels","overflow"] {
        require((result[key] as? [Any])?.isEmpty == true,key)
    }
    require(result["eleven"] as? String == "6,240 coprime to 2,310" &&
            result["thirteen"] as? String == "5,760 coprime to 30,030", "Cutoffs")
    require(result["seam"] as? String == "30,030" && result["reflection"] as? String == "0" &&
            result["midpoint"] as? String == "15,015", "Reflection")
    view.layoutSubtreeIfNeeded()
    insideWidth("restored")
}
if save {
    for id in a.dropFirst(5) {
        guard let elem=doc.getElementById(id) else {require(false,"Unknown snapshot ID "+id);exit(1)}
        var y=Int(elem.offsetTop)
        var parent=elem.offsetParent
        while let p=parent {y+=Int(p.offsetTop);parent=p.offsetParent}
        let h=min(Int(view.bounds.height),id=="contents" ? 965 : min(1150,max(375,Int(elem.offsetHeight)+130)))
        let rect=NSRect(x:0,y:max(0,min(Int(view.bounds.height)-h,y-63)),width:width,height:h)
        let rep=view.bitmapImageRepForCachingDisplay(in:rect)!
        view.cacheDisplay(in:rect,to:rep)
        try rep.representation(using:.png,properties:[:])!.write(to:root.appendingPathComponent(stem+"-"+id+".png"))
    }
}
