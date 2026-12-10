"""Extract copy-doc text line by line, with tracked changes rejected.

Usage:
  python parse_copy.py <input> [output]

<input> can be:
  - a .docx file
  - a JSON file saved by a Drive connector export, shaped like {"content": "<base64 .docx>"}
  - a .md or .txt file (lines are copied as they are)

Writes one non-empty line per paragraph to [output] (default: copy.txt).
Insertions suggested in tracked changes are dropped and deletions are restored,
so the result is the doc's current, accepted copy.
"""
import base64
import io
import json
import re
import sys
import zipfile

ENTITIES = {"&amp;": "&", "&lt;": "<", "&gt;": ">", "&quot;": '"', "&apos;": "'"}


def docx_bytes(path):
    if path.lower().endswith(".json"):
        with open(path) as f:
            return base64.b64decode(json.load(f)["content"])
    with open(path, "rb") as f:
        return f.read()


def lines_from_docx(raw):
    xml = zipfile.ZipFile(io.BytesIO(raw)).read("word/document.xml").decode()
    xml = re.sub(r"<w:ins [^>]*>.*?</w:ins>", "", xml, flags=re.S)  # reject insertions
    xml = re.sub(r"<w:del [^>]*>(.*?)</w:del>", r"\1", xml, flags=re.S)  # restore deletions
    xml = xml.replace("w:delText", "w:t")
    out = []
    for para in re.findall(r"<w:p[ >].*?</w:p>", xml, flags=re.S):
        text = "".join(re.findall(r"<w:t(?: [^>]*)?>([^<]*)</w:t>", para))
        for k, v in ENTITIES.items():
            text = text.replace(k, v)
        if text.strip():
            out.append(text.strip())
    return out


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    src = sys.argv[1]
    dst = sys.argv[2] if len(sys.argv) > 2 else "copy.txt"
    if src.lower().endswith((".md", ".txt")):
        with open(src) as f:
            lines = [l.strip() for l in f if l.strip()]
    else:
        lines = lines_from_docx(docx_bytes(src))
    with open(dst, "w") as f:
        f.write("\n".join(lines))
    print(f"{len(lines)} lines written to {dst}")


if __name__ == "__main__":
    main()
