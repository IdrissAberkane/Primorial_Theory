"""Bundle the checked local book with its opening and proof guide, without publishing."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

import build

BOOK = "Primorial_Theory.html"
FILES = (BOOK, "FINOGA.html", "Ranking.html")


def run(script, *args):
    subprocess.run([sys.executable, "-B", script, *args], cwd=build.ROOT, check=True)


def sums(folder):
    result = []
    for name in FILES:
        with (folder / name).open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        result.append(f"{digest}  {name}\n")
    return "".join(result)


def guide(html, anchors):
    """Check links that the guide constructs only when a result card becomes visible."""
    payload = re.search(r'<script type="application/json" id="data">(.*?)</script>', html, re.S)
    if not payload:
        raise ValueError("Missing embedded ranking")
    data = json.loads(payload[1])
    rows = data["rows"]
    codes = {entry["id"] for entry in rows}
    expected = {key for key in anchors if re.fullmatch(r"[A-Z0-9]+\.(?:LEM|THM)\d{3}", key)}
    if data["book"] != BOOK or codes != expected or len(rows) != len(codes):
        raise ValueError(("Book and proof guide disagree", sorted(codes ^ expected)[:10]))
    direct = {key for row in rows for col in ("inputs", "users") for key in row[col].split()}
    charts = {key for row in rows for key in row["charts"]}
    if charts != data["charts"].keys():
        raise ValueError("Ranking chart labels have changed")
    targets = direct | {"chart-" + key for key in charts} | {v[0] for v in data["proved"].values()}
    if not targets <= anchors or any(key not in codes for _, keys in data["routes"] for key in keys):
        raise ValueError(("Unresolved proof references", sorted(targets - anchors)[:10]))
    for score, rank in (("utility", "u"), ("power", "p")):
        values = [row[score] for row in rows]
        ranks = {v: 1 + sum(other > v for other in values) for v in set(values)}
        if any(row[rank] != ranks[row[score]] for row in rows):
            raise ValueError(f"Inconsistent ties in {score}")
    print(len(rows), "rank pairs,", len(charts), "linked charts and", len(direct), "proof references")


def validate(folder):
    """Use only the three delivered files and their checksum list."""
    if sums(folder) != (folder / "SHA256SUMS").read_text():
        raise ValueError("The snapshot differs from its manifest")
    book = (folder / BOOK).read_text()
    build.verify(book)
    anchors = set(re.findall(r'\bid="([^"]+)"', book))
    for name in FILES[1:]:
        html = (folder / name).read_text()
        if name == "FINOGA.html":
            build.verify(html.split("<body>", 1)[1])
        else:
            guide(html, anchors)
        references = re.findall(r'\bhref="([^"]+)"', html)
        cross = [ref for ref in references if not ref.startswith(("#", "https:", "http:", "mailto:"))]
        unknown = [ref for ref in cross if not ref.startswith(BOOK + "#")
                   or ref.split("#", 1)[1] not in anchors]
        if unknown or not cross:
            raise ValueError((name, "Check links to the full book", unknown[:10]))
        print(name, len(cross), "links to", len(set(cross)), "distinct book anchors")
    print("PASS | three offline files, internal references and SHA256SUMS")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("label", help="Name of a new directory in the external Build folder")
    parser.add_argument("--check", action="store_true", help="Verify an existing bundle without rebuilding")
    args = parser.parse_args()
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]*", args.label):
        parser.error("Use a single directory name beginning with a letter or digit")
    parent = build.BUILD / args.label
    if parent.is_symlink():
        parser.error("Use a directory inside Build")
    target = parent / "readers"
    if args.check:
        validate(target)
        return
    parent.mkdir(parents=True, exist_ok=True)
    if target.is_symlink() or (target.exists() and any(target.iterdir())):
        parser.error("Readers already exist. Use --check or choose a fresh label.")
    run("Tools/rank_finoga.py", "--check")
    run("Tools/rank_finoga_sources.py", "--check")
    with tempfile.TemporaryDirectory(dir=parent) as tmp:
        folder = Path(tmp) / "readers"
        folder.mkdir()
        book = folder / BOOK
        shutil.copyfile(build.BUILD / BOOK, book)
        run("Edition/finoga_preview.py", str(book))
        run("Tools/rank_finoga.py", "--reader", str(book))
        run("Tools/rank_finoga.py", "--reader", str(book), "--check")
        (folder / "SHA256SUMS").write_text(sums(folder))
        validate(folder)
        folder.rename(target)
    print(target)


if __name__ == "__main__":
    main()
