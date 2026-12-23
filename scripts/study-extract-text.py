#!/usr/bin/env python3
"""Extract the frozen canonical text of one study paper from its PDF.

EVALUATION_PROTOCOL.md section 4 fixes the PDF-to-text tool and version
(item 6) and a canonical text file and hash per paper (item 7); section 11.2
locates the annotators' key phrases in that text. Run this before reading the
paper's H0 output (study/DEVIATIONS.md, D-pre-2, safeguard 2).

Usage (from anywhere):
  scripts/study-extract-text.py <paper-id> <paper.pdf>

Use the unmarked PDF of the edition the annotator worked from, and keep that
file: publishers stamp or revise downloads, so a later copy may not match.
PDFs carrying highlights or notes are refused, because typed notes would
leak into the text.

Writes, under study/canonical/:
  <paper-id>.txt   UTF-8 text as extracted, not normalised. Pages are
                   separated by one form feed, so page N of the PDF is
                   text.split("\\f")[N - 1].
  <paper-id>.json  SHA-256 of the PDF and of the text, the tool version and
                   flags, and each page's number and label in the PDF. The
                   label often differs from the number printed on the page
                   (an unnumbered cover shifts it), so use the page number.

The .txt is git-ignored, since not every paper's licence allows
redistribution; the .json is committed. Nothing is ever overwritten: running
again on the same PDF verifies the recorded hashes, and restores the .txt if
it is missing.
"""

import argparse
import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "study" / "canonical"

# The pinned tool (section 4, item 6). Changing the version or the flags can
# change every canonical text: after the study tag that is an amendment.
PYMUPDF_VERSION = "1.28.2"
FLAGS = ("TEXT_PRESERVE_LIGATURES", "TEXT_PRESERVE_WHITESPACE",
         "TEXT_MEDIABOX_CLIP")


def die(msg):
    sys.exit(f"study-extract-text: error: {msg}")


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def write(path, data):
    """Write through a temporary file, so an interrupted run leaves no partial
    output. The name ends in .txt to stay git-ignored."""
    tmp = path.with_name(f".{path.name}.tmp.txt")
    tmp.write_bytes(data)
    os.replace(tmp, path)


def load_tool():
    install = f"python3 -m pip install 'PyMuPDF=={PYMUPDF_VERSION}'"
    try:
        import pymupdf
    except ImportError:
        die(f"PyMuPDF is not installed. Run:  {install}")
    if pymupdf.__version__ != PYMUPDF_VERSION:
        die(f"PyMuPDF {pymupdf.__version__} is installed, but the study is "
            f"pinned to {PYMUPDF_VERSION}. Run:  {install}")
    return pymupdf


def extract(pymupdf, pdf):
    """Return (text, page records) for the PDF given as bytes."""
    try:
        doc = pymupdf.open(stream=pdf, filetype="pdf")
    except Exception as e:  # PyMuPDF raises several unrelated types here
        die(f"cannot open the PDF: {e}")
    if not doc.is_pdf:  # PyMuPDF also opens HTML and other formats
        die("the file is not a PDF (a saved web page?)")
    if doc.needs_pass:
        die("the PDF is password-protected")
    damaged = "the PDF is damaged or incomplete; download it again"
    if doc.is_repaired:
        die(damaged)
    flags = 0
    for name in FLAGS:
        flags |= getattr(pymupdf, name)
    texts, pages = [], []
    for number, page in enumerate(doc, start=1):
        markup = sorted({a.type[1] for a in page.annots()})
        if markup:
            die(f"page {number} carries annotations ({', '.join(markup)}); "
                "use the unmarked PDF")
        # annots() skips form fields, whose values would reach the text. This
        # changes the document in memory only.
        doc.xref_set_key(page.xref, "Annots", "null")
        page = doc.reload_page(page)
        # The form feed is reserved as the page separator.
        text = page.get_text("text", flags=flags, sort=False).replace("\f", " ")
        texts.append(text)
        pages.append({"page": number, "label": page.get_label() or None,
                      "chars": len(text)})
    if doc.is_repaired:  # damage can also surface while reading the pages
        die(damaged)
    if not any(t.strip() for t in texts):
        die("the PDF has no text layer (scanned images?)")
    return "\f".join(texts), pages


def main():
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paper_id", help="lowercase surname+year, e.g. marques2025")
    ap.add_argument("pdf", type=Path)
    args = ap.parse_args()
    paper = args.paper_id
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", paper):
        die(f"paper-id '{paper}' is not lowercase surname+year, e.g. marques2025")
    pymupdf = load_tool()
    try:
        pdf = args.pdf.read_bytes()
    except OSError as e:
        die(f"cannot read the PDF: {e}")

    text, pages = extract(pymupdf, pdf)
    data = text.encode("utf-8")
    record = {
        "paper_id": paper,
        "pdf": {"sha256": sha256(pdf), "bytes": len(pdf), "pages": len(pages)},
        "text": {"sha256": sha256(data), "chars": len(text)},
        "tool": {"name": "PyMuPDF", "version": PYMUPDF_VERSION,
                 "flags": list(FLAGS)},
        "extracted_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "pages": pages,
    }

    txt, manifest = OUT / f"{paper}.txt", OUT / f"{paper}.json"
    recorded = manifest.exists()
    if recorded:
        try:
            old = json.loads(manifest.read_text(encoding="utf-8"))
            hashes = {part: old[part]["sha256"] for part in ("pdf", "text")}
        except (ValueError, KeyError, TypeError):
            die(f"{manifest} is damaged; restore it from git")
        for part, what in (("pdf", "PDF"), ("text", "extracted text")):
            if hashes[part] != record[part]["sha256"]:
                die(f"this {what} differs from the one recorded in {manifest}; "
                    "nothing written")
    if txt.exists() and txt.read_bytes() != data:
        die(f"{txt} differs from the text of this PDF; nothing written")

    OUT.mkdir(parents=True, exist_ok=True)
    status = "Verified"
    if not txt.exists():
        write(txt, data)
        status = "Restored" if recorded else "Wrote"
    if not recorded:
        write(manifest, (json.dumps(record, indent=2, ensure_ascii=False)
                         + "\n").encode("utf-8"))
        status = "Wrote"

    labels = [p["label"] for p in pages if p["label"]]
    print(f"{status} {txt.relative_to(ROOT)} and {manifest.relative_to(ROOT)}")
    print(f"  {len(pages)} pages, {len(text)} characters, PDF page labels: "
          + (f"{labels[0]} to {labels[-1]}" if labels else "none in this PDF"))
    print(f"  PDF  sha256 {record['pdf']['sha256']}")
    print(f"  text sha256 {record['text']['sha256']}")
    empty = [str(p["page"]) for p, t in zip(pages, text.split("\f")) if not t.strip()]
    if empty:
        print(f"WARNING: no text on page(s) {', '.join(empty)}")
    if "\ufffd" in text:
        print(f"WARNING: {text.count(chr(0xfffd))} character(s) could not be "
              "decoded (U+FFFD)")


if __name__ == "__main__":
    main()
