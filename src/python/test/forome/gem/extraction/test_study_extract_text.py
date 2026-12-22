"""Tests for scripts/study-extract-text.py, the canonical-text extractor.

The script is copied into a temporary repository skeleton and run on small
PDFs built with PyMuPDF, so nothing is written to the real study/ directory.
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[6] / "scripts" / "study-extract-text.py"
pymupdf = pytest.importorskip("pymupdf")
pytestmark = pytest.mark.skipif(
    f'PYMUPDF_VERSION = "{pymupdf.__version__}"' not in SCRIPT.read_text(encoding="utf-8"),
    reason="installed PyMuPDF is not the version pinned for the study")


@pytest.fixture()
def repo(tmp_path):
    (tmp_path / "scripts").mkdir()
    shutil.copy(SCRIPT, tmp_path / "scripts")
    return tmp_path


def make_pdf(path, texts, annotate=None, labels=None, **save):
    doc = pymupdf.open()
    for t in texts:
        page = doc.new_page()
        if t:
            page.insert_text((72, 72), t)
    if annotate:
        annotate(doc[0])
    if labels:
        doc.set_page_labels(labels)
    doc.save(path, **save)
    return path


def run(repo, *args, cwd=None, env=None):
    return subprocess.run(
        [sys.executable, str(repo / "scripts" / SCRIPT.name), *map(str, args)],
        cwd=cwd or repo, env={**os.environ, **(env or {})},
        capture_output=True, text=True, encoding="utf-8")


def outputs(repo, paper="smith2024"):
    out = repo / "study" / "canonical"
    return out / f"{paper}.txt", out / f"{paper}.json"


def test_writes_text_and_matching_hashes_from_any_directory(repo, tmp_path):
    pdf = make_pdf(tmp_path / "p.pdf", ["First page.", "Second page."],
                   labels=[{"startpage": 0, "style": "D", "firstpagenum": 323}])
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    r = run(repo, "smith2024", pdf, cwd=elsewhere)
    assert r.returncode == 0, r.stderr
    txt, manifest = outputs(repo)
    m = json.loads(manifest.read_text(encoding="utf-8"))
    assert m["pdf"]["sha256"] == hashlib.sha256(pdf.read_bytes()).hexdigest()
    assert m["text"]["sha256"] == hashlib.sha256(txt.read_bytes()).hexdigest()
    pages = txt.read_bytes().decode("utf-8").split("\f")
    assert [p.strip() for p in pages] == ["First page.", "Second page."]
    assert [(p["page"], p["label"]) for p in m["pages"]] == [(1, "323"), (2, "324")]
    assert [p["chars"] for p in m["pages"]] == [len(p) for p in pages]
    assert sorted(txt.parent.iterdir()) == [manifest, txt]  # no temporary files


def test_rerun_verifies_and_restores_without_touching_the_manifest(repo, tmp_path):
    pdf = make_pdf(tmp_path / "p.pdf", ["Text."])
    assert run(repo, "smith2024", pdf).returncode == 0
    txt, manifest = outputs(repo)
    before = txt.read_bytes(), manifest.read_bytes()
    assert run(repo, "smith2024", pdf).stdout.startswith("Verified")
    txt.unlink()  # a fresh clone has the manifest but not the ignored text
    assert run(repo, "smith2024", pdf).stdout.startswith("Restored")
    assert (txt.read_bytes(), manifest.read_bytes()) == before


def test_never_overwrites(repo, tmp_path):
    pdf = make_pdf(tmp_path / "p.pdf", ["Text."])
    other = make_pdf(tmp_path / "q.pdf", ["Other text."])
    assert run(repo, "smith2024", pdf).returncode == 0
    txt, manifest = outputs(repo)
    before = txt.read_bytes(), manifest.read_bytes()
    r = run(repo, "smith2024", other)
    assert r.returncode == 1 and "this PDF differs" in r.stderr
    assert (txt.read_bytes(), manifest.read_bytes()) == before
    txt.write_bytes(b"edited by hand")
    r = run(repo, "smith2024", pdf)
    assert r.returncode == 1 and "differs from the text of this PDF" in r.stderr
    manifest.unlink()  # a stray text without a manifest is not adopted either
    assert run(repo, "smith2024", pdf).returncode == 1
    assert txt.read_bytes() == b"edited by hand" and not manifest.exists()


def test_restore_requires_the_recorded_text_hash(repo, tmp_path):
    pdf = make_pdf(tmp_path / "p.pdf", ["Text."])
    assert run(repo, "smith2024", pdf).returncode == 0
    txt, manifest = outputs(repo)
    m = json.loads(manifest.read_text(encoding="utf-8"))
    m["text"]["sha256"] = "0" * 64
    manifest.write_text(json.dumps(m), encoding="utf-8")
    txt.unlink()
    r = run(repo, "smith2024", pdf)
    assert r.returncode == 1 and "extracted text differs" in r.stderr
    assert not txt.exists()


@pytest.mark.parametrize("damaged", ["", "{}", "[]", "<<<<<<< HEAD"])
def test_damaged_manifest_is_named(repo, tmp_path, damaged):
    pdf = make_pdf(tmp_path / "p.pdf", ["Text."])
    txt, manifest = outputs(repo)
    manifest.parent.mkdir(parents=True)
    manifest.write_text(damaged)
    r = run(repo, "smith2024", pdf)
    assert r.returncode == 1 and "smith2024.json is damaged" in r.stderr
    assert manifest.read_text() == damaged and not txt.exists()


def test_text_is_kept_as_extracted(repo, tmp_path):
    """Drawing order and ligatures survive, undecodable characters are
    reported, and a form feed inside a page does not split it."""
    doc = pymupdf.open()
    page = doc.new_page()
    page.insert_text((72, 400), "low")
    ref = page.get_contents()[0]
    actual = "A\f\ufb01\ufffdB".encode("utf-16-be").hex().encode()
    doc.update_stream(ref, b"/Span <</ActualText <FEFF" + actual + b">>> BDC\n"
                      + doc.xref_stream(ref) + b"\nEMC")
    page.insert_text((72, 72), "top")
    doc.save(tmp_path / "p.pdf")
    r = run(repo, "smith2024", tmp_path / "p.pdf")
    assert r.returncode == 0 and "1 character(s) could not be decoded" in r.stdout, r.stderr
    text = outputs(repo)[0].read_bytes().decode("utf-8")
    assert "\f" not in text and "\ufb01" in text
    assert text.index("B") < text.index("top")


@pytest.mark.parametrize("annotate, kind", [
    (lambda p: p.add_highlight_annot(p.search_for("Text")[0]), "Highlight"),
    (lambda p: p.add_freetext_annot(pymupdf.Rect(72, 200, 300, 240), "NOTE"), "FreeText"),
    (lambda p: p.add_text_annot((72, 200), "NOTE"), "Text"),
])
def test_marked_up_pdf_is_refused(repo, tmp_path, annotate, kind):
    pdf = make_pdf(tmp_path / "p.pdf", ["Text."], annotate=annotate)
    r = run(repo, "smith2024", pdf)
    assert r.returncode == 1 and kind in r.stderr and "unmarked" in r.stderr
    assert "NOTE" not in r.stdout + r.stderr
    assert not (repo / "study").exists()


def test_links_are_not_markup(repo, tmp_path):
    pdf = make_pdf(tmp_path / "p.pdf", ["Text."], annotate=lambda p: p.insert_link(
        {"kind": pymupdf.LINK_URI, "from": pymupdf.Rect(72, 60, 100, 80),
         "uri": "https://example.org"}))
    assert run(repo, "smith2024", pdf).returncode == 0


def test_form_field_values_stay_out_of_the_text(repo, tmp_path):
    def field(page):
        w = pymupdf.Widget()
        w.field_name, w.field_type = "f", pymupdf.PDF_WIDGET_TYPE_TEXT
        w.rect, w.field_value = pymupdf.Rect(72, 200, 300, 230), "NOTE"
        page.add_widget(w)
    pdf = make_pdf(tmp_path / "p.pdf", ["Text."], annotate=field)
    assert "NOTE" in pymupdf.open(pdf)[0].get_text()
    assert run(repo, "smith2024", pdf).returncode == 0
    assert outputs(repo)[0].read_bytes().decode("utf-8").strip() == "Text."


def test_unusable_input_is_refused(repo, tmp_path):
    blank = make_pdf(tmp_path / "blank.pdf", ["", ""])
    locked = make_pdf(tmp_path / "locked.pdf", ["Text."], user_pw="x", owner_pw="y",
                      encryption=pymupdf.PDF_ENCRYPT_AES_256)
    whole = make_pdf(tmp_path / "whole.pdf", ["Text."] * 3).read_bytes()
    cut, half = tmp_path / "cut.pdf", tmp_path / "half.pdf"
    cut.write_bytes(whole[:len(whole) * 9 // 10])
    half.write_bytes(whole[:len(whole) // 2])
    junk = tmp_path / "junk.pdf"
    junk.write_bytes(b"<html>403 Forbidden</html>")
    for pdf, why in ((blank, "no text layer"), (locked, "password-protected"),
                     (cut, "damaged or incomplete"),
                     (half, "damaged or incomplete"), (junk, "not a PDF"), (tmp_path / "missing.pdf", "cannot read")):
        r = run(repo, "smith2024", pdf)
        assert r.returncode == 1 and why in r.stderr, (pdf.name, r.stderr)
        assert "Traceback" not in r.stderr, r.stderr
    r = run(repo, "Smith 2024", blank)
    assert r.returncode == 1 and "not lowercase" in r.stderr
    assert not (repo / "study").exists()


def test_blank_page_is_reported(repo, tmp_path):
    r = run(repo, "smith2024", make_pdf(tmp_path / "p.pdf", ["Text.", ""]))
    assert r.returncode == 0 and "no text on page(s) 2" in r.stdout


def test_other_tool_version_is_refused(repo, tmp_path):
    pdf = make_pdf(tmp_path / "p.pdf", ["Text."])
    fake = tmp_path / "fake"
    fake.mkdir()
    (fake / "pymupdf.py").write_text('__version__ = "0.0.1"\n')
    r = run(repo, "smith2024", pdf, env={"PYTHONPATH": str(fake)})
    assert r.returncode == 1 and "0.0.1" in r.stderr and "pinned" in r.stderr
    assert not (repo / "study").exists()
