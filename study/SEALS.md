# Seal ledger

Append-only record of sealed study stages
(`protocols/EVALUATION_PROTOCOL.md` section 9). Each entry names the seal
commit and its annotated tag, which carries the same record. The ledger
entry is committed separately, immediately after the seal commit, because
a commit cannot contain the hashes of its own content.

Verify any listed file with: `git cat-file blob <blob-id> | shasum -a 256`.

## S-1: marques2025 H0 (manual annotation, first pass)

- Sealed: 2026-10-15 00:12:23 EDT by the study lead.
- Seal commit: 5cfd9d852d6a58303870cec62c951a03edf5f57f
- Tag: `study-marques2025-h0` (annotated)
- Paper: Marques et al. 2025, J. Psychiatry Neurosci. 50:E323-E333
  (doi:10.1139/jpn-25-0017); approved stress-stratum paper.
- Converter: worksheet_to_yaml v2.0, 0 errors, 2 advisory warnings.
- Validation: gem-validate PASS (all annotations conform to the SHACL
  shapes), 2026-10-15.
- Files (git blob id; sha256 of blob content):
  - `study/processed/marques2025/h0/effort.csv`
    blob `2c14fcce823cf8913810ed821880386b32c5db93`
    sha256 `8ea81ffd3c548b4f77094cd96c762c2fbd63a65dc1f18752b0834577f4b9aa21`
  - `study/processed/marques2025/h0/h0.yaml`
    blob `613b1011cab4bf3af5c0c51159cc90226dcb5952`
    sha256 `6c572b69155cd025f8b03c1192a07030be2864bdfec671a7cef7d851a64f6c52`
  - `study/raw/marques2025/h0.xlsx`
    blob `53d8d5523655d58c8aa0e900fa6ff62a7445e384`
    sha256 `59ac813fd1903dde66c5e8345e57ab58578ce6c7e91878d99b6c70a4e1472f56`
- Note: worksheet-version-2 metadata (pass_code, protocol_version,
  worksheet_version, five Effort columns) was applied by the study lead
  to the export locally; the source Google Sheet remains version 1 and
  carries identical annotation content, verified cell by cell against
  the live sheet on 2026-10-15.

## S-2: boivin2026 H0 (manual annotation, first pass)

- Sealed: 2026-12-23 00:05:26 EST by the study lead.
- Seal commit: 0f0dcd5f3418d0cbf2be08d271cf4ce2df46c56c
- Tag: `study-boivin2026-h0` (annotated)
- Paper: Boivin et al. 2026, Nat Genet 58(3):517-529
  (doi:10.1038/s41588-026-02507-z); typical-stratum paper, slot A1.
- Converter: worksheet_to_yaml v2.0, 0 errors, 0 warnings.
- Validation: gem-validate PASS (all annotations conform to the SHACL
  shapes), 2026-12-22.
- Files (git blob id; sha256 of blob content):
  - `study/processed/boivin2026/h0/effort.csv`
    blob `5e14d659b38a86b76372bea9cc4a27dbfa360814`
    sha256 `18bd69fea31750b61513ab75bf180356293605ffeedb2ad7d3a3a263c2fa74f6`
  - `study/processed/boivin2026/h0/h0.yaml`
    blob `e9ea0d63ce0cbefa43dec8721b6c722797586d1f`
    sha256 `aaa43a7b7373b072f4bc9dd9f564d6098c78d6e41de46e6adfadf020d5323867`
  - `study/raw/boivin2026/h0.xlsx`
    blob `5fda0e499bf879e62a0007910923cdd361b5a264`
    sha256 `06b104da5cfd9d0560784191436209c44603c0f4bb45e6d2b56f3e3722ea48da`
- Note: Page values are printed journal pages, as the annotator confirmed on
  2026-12-22; PDF page = printed page - 516.
  The export was taken from the annotator's Google Sheet through the
  Drive connector on 2026-12-22, after the annotator's last
  confirmation. Claude Code exported, converted and validated the
  files and made the seal commit at the study lead's request.
  Before sealing, a script looked up the key phrases in the canonical
  text. Only counts were reported to the study lead, and no result
  was passed to the annotator.
  See study/DEVIATIONS.md, D-pre-4, for the TRUE/FALSE columns.

## S-3: chen2026 H0 (manual annotation, first pass)

- Sealed: 2026-12-23 00:05:26 EST by the study lead.
- Seal commit: c04b70b0af478ac8c88c05d9c8ffaa9755a4b31d
- Tag: `study-chen2026-h0` (annotated)
- Paper: Chen et al. 2026, Am J Hum Genet 113(8):1585-1603
  (doi:10.1016/j.ajhg.2026.07.002); typical-stratum paper, slot A2.
- Converter: worksheet_to_yaml v2.0, 0 errors, 0 warnings.
- Validation: gem-validate PASS (all annotations conform to the SHACL
  shapes), 2026-12-22.
- Files (git blob id; sha256 of blob content):
  - `study/processed/chen2026/h0/effort.csv`
    blob `2cea2341707b934826b603cd8d7351513f44865f`
    sha256 `7900fc30ad965aa56480ac1f9c4ea77d0ef7f2b7deea31b9ade3e85de648e8dc`
  - `study/processed/chen2026/h0/h0.yaml`
    blob `406d4451c7e1fd757d9e9580b8e5a772fb89e9dc`
    sha256 `6d2758663b35408deafecf34bb2e9fab2567f784b98955d7074158d86e424b8a`
  - `study/raw/chen2026/h0.xlsx`
    blob `2d9fcb0e315a217549627b60ad18a618a14be549`
    sha256 `0f5f15af09c152c73d91666cc5f1f921d3c8ada47a006be21b71f952673289ea`
- Note: Page values are printed journal pages, as the annotator confirmed on
  2026-12-22; PDF page = printed page - 1583.
  The export was taken from the annotator's Google Sheet through the
  Drive connector on 2026-12-22, after the annotator's last
  confirmation. Claude Code exported, converted and validated the
  files and made the seal commit at the study lead's request.
  Before sealing, a script looked up the key phrases in the canonical
  text. Only counts were reported to the study lead, and no result
  was passed to the annotator.
  See study/DEVIATIONS.md, D-pre-4, for the TRUE/FALSE columns.

## S-4: ramkhalawan2026 H0 (manual annotation, first pass)

- Sealed: 2026-12-29 21:53:25 EST by the study lead.
- Seal commit: 58472b9495194fce14198f2fd0a02552da43bddd
- Tag: `study-ramkhalawan2026-h0` (annotated)
- Paper: Ramkhalawan et al. 2026, HGG Adv 7(3):100631
  (doi:10.1016/j.xhgg.2026.100631); typical-stratum paper, slot B1.
- Converter: worksheet_to_yaml v2.0, 0 errors, 0 warnings.
- Validation: gem-validate PASS (all annotations conform to the SHACL
  shapes), 2026-12-29.
- Files (git blob id; sha256 of blob content):
  - `study/processed/ramkhalawan2026/h0/effort.csv`
    blob `066fbff096a7748afb485ac544d506b462e0111a`
    sha256 `3d92fb2782b9327b97437146e269d416db6655e17ad28598f4dd91a2171d8dca`
  - `study/processed/ramkhalawan2026/h0/h0.yaml`
    blob `fcabc54df3373a8cc90e2193993549cc4061e669`
    sha256 `fe8862cdcd60f687062ccba4739c750f63b5b1f27e1530373da6b9d967b3ebee`
  - `study/raw/ramkhalawan2026/h0.xlsx`
    blob `1eec291d3dadba40cbc8d50ea33b69019d8a0958`
    sha256 `00afcf4f47f8629f1d60781d70405cb600981d5f88a95a860b90fb70f874bf91`
- Note: Page values need no conversion: in this paper the printed page
  number equals the PDF page position on all 12 pages.
  The export was taken from the annotator's Google Sheet through the
  Drive connector on 2026-12-29. The sheet was last changed on
  2026-12-28, before the annotator's message submitting it, and had
  not changed when checked again after the seal commit. Claude Code
  exported, converted and validated the files; the study lead made the
  seal commit.
  The canonical text record (study/canonical/ramkhalawan2026.json,
  commit c3689d8a9cdf3fc8c076cf769f7b498333f46da6) was made by Claude
  Code, which ran scripts/study-extract-text.py on the paper's PDF
  after finding that the study lead's run of the script had used the
  boivin2026 PDF by mistake. The record from that run was never
  committed. The study lead committed the new record.
  Before sealing, a script looked up the key phrases in the canonical
  text. Only counts were reported to the study lead, and no result was
  passed to the annotator.
  The fault in study/DEVIATIONS.md, D-pre-4, does not affect this
  sheet: its four TRUE/FALSE columns have the plain-text format and
  are filled on every item they apply to.
