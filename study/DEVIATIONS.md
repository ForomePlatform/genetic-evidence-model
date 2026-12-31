# Pre-tag deviations and out-of-protocol events

Events before the study tag that bear on the evaluation study
(`protocols/EVALUATION_PROTOCOL.md`). Reviewed when the tag is assembled;
events affecting papers that remain in the study are carried into
`study/AMENDMENTS.md` as pre-existing deviations.

## D-pre-1 (2026-10-11): Study-lead AI-assisted review of an annotator draft

- Paper: Marques et al. 2025, J. Psychiatry Neurosci. 50:E323–E333
  (doi:10.1139/jpn-25-0017); approved stress-stratum paper, first exercise
  of `EPIGENETICS`.
- The study lead reviewed the annotator's draft with AI assistance
  (claude.ai session, Claude Fable 5), outside every review route defined in
  §8 (not SR, WR, or RH). §8.1 binds the annotator, not the study lead, but
  the pass is out of protocol.
- Consequences recorded:
  1. The study lead is no longer provenance-blind for this paper (§11.1).
     The paper remains in the stress stratum; its alignment and
     disagreement coding are handled as a documented exception and it
     contributes no headline agreement estimate.
  2. No content from the AI session reaches the annotator before his sealed
     passes on this paper, including the Stage-5 washout re-annotation, are
     complete (§3.4, §8.5, §9).
  3. Schema clarifications arising from the review were adopted by the
     study lead on 2026-10-11 and applied pre-tag on 2026-10-11 as
     documentation notes in `schema/dimensions.md` and candidates
     CE-M1/CE-M2 in `KNOWN_LIMITATIONS.md`. The annotator's existing drafts
     of this paper predate those notes; disagreements attributable to them
     are coded to the protocol-ambiguity category, not against the
     annotator. This includes differences between those drafts and the
     Stage-5 washout re-annotation of this paper, which will run under the
     notes: such differences are rule change, not annotator instability.

## D-pre-2 (2026-10-24): Typical-stratum H0 may begin before the study tag

- Decision by the study lead: the annotator may begin H0 on accepted
  typical-stratum papers before the study tag is assembled, and may
  interleave intake screening (§6.4) and annotation in any order. Papers
  are annotated in the order in which they filled their slots
  (`study/PAPERS.md` §1.9), starting with PMID 41703050.
- §4 requires the tag before Stage 1 begins; Stage 1 already began pre-tag
  with the marques2025 H0 (ledger entry S-1). At this date the following
  §4 items are incomplete: the skill bundles and their hashes (item 2),
  the AI model and execution settings (items 4 and 5), the extraction tool
  and the canonical texts (items 6 and 7), the analysis code and the open
  decision in `study/PAPERS.md` §3 item 4 (item 8), and `study/RULINGS.md`
  (item 10). The study lead chose not to hold the annotator's work for
  them.
- Safeguards:
  1. Each H0 runs under the schema, annotation protocol and worksheet
     (version 2) committed when it starts. Any change to these before the
     tag is recorded here, and disagreements attributable to it are coded
     as rule change, not against the annotator (as in D-pre-1).
  2. The canonical text of each study paper is extracted mechanically with
     the tool fixed under item 6, and hashed, before the study lead reads
     that paper's H0 output.
  3. The remaining §4 items, including the AI materials and the analysis
     code, are completed and tagged before Stage 3 begins; H0 content is
     not used in completing them.
  4. Intake outcomes recorded after the annotator's first typical-stratum
     H0 began are identifiable from the draw-log dates and the worksheet
     start dates, so the analysis can compare them with earlier outcomes.

## D-pre-3 (2026-11-23): Clarification of intake criterion 4 for non-human evidence

- The study lead adopted the following clarification of the §6.4
  criterion-4 scope judgement: "Non-human genetic evidence is eligible
  when the genetic-entity-to-phenotype claims have a clear, substantiated
  connection to human biology or health. This includes relevant
  comparative or experimental organism research and pathogen genetics
  bearing on human infection, virulence, or antimicrobial resistance.
  Generic statements of potential human relevance are insufficient."
- Applied pre-tag on 2026-11-23 as a documentation note under §6.4 in
  `protocols/EVALUATION_PROTOCOL.md` and as a sub-note on question 4 of
  the intake screening page (`scripts/intake_screen/index.html`); the
  frame, candidate order and draw procedure (`draw_data.json`,
  `scripts/study_draw.py`) are unchanged.
- The clarification restates the judgement as applied rather than
  changing it. All 29 outcomes recorded before this date (5 passes, 24
  fails) were reviewed: the 5 passed papers are human-subject studies,
  and no rejected paper was pathogen genetics bearing on human
  infection, virulence or antimicrobial resistance, so no recorded
  outcome turns on the clarified text. Intake outcomes are final (§6.4)
  and stand as recorded; outcomes from this date run under the
  clarified text and are identifiable from the draw-log dates (as in
  D-pre-2, safeguard 4).

## D-pre-4 (2026-12-21): Worksheet dropdowns rejected TRUE and FALSE

- Fault: on the worksheet's `Items` tab, the dropdowns of the four boolean
  columns (`mendelian_segregation`, `exact_variant`,
  `genetic_background_considered`, `cited_evidence`) rejected both listed
  values with "Not in the enumeration". The template lists TRUE and FALSE as
  text, while Google Sheets turns a picked value into a boolean, which does
  not match the list. The annotator reported it on 2026-12-21 while
  correcting the chen2026 H0.
- Fix: the boolean cells are formatted as plain text. The study lead
  confirmed on 2026-12-21, in a copy of the master sheet, that the
  `mendelian_segregation` dropdown then accepts a value; the other three
  columns use the same list and rule. The change is applied to
  `templates/GEM_annotation_worksheet.xlsx`, and by hand to the shared master
  sheet and the annotator's unsealed sheets. Columns, listed values and the
  converter are unchanged, so `worksheet_version` stays 2.
- Papers affected: every H0 begun before the fix, namely marques2025 (sealed,
  S-1), boivin2026 and chen2026. All four columns are blank in all three, and
  a blank does not show whether the annotator left the field empty by choice
  or could not fill it.
- Consequences:
  1. boivin2026 and chen2026: before sealing, the annotator reviews these
     four columns and enters the values that apply. The time is logged as
     `correction`.
  2. marques2025: the sealed H0 is not changed. Disagreements caused by
     blanks in these columns are coded "other, with explanation" (§11.5,
     worksheet fault), not against the annotator. Values first entered in
     these columns at self-review are reported separately from self-review
     changes (§11.8, question 4).
  3. The annotator's message reporting the fault stated the values intended
     for some of these fields in one chen2026 item. It reached the study lead
     before that paper's canonical text was hashed (D-pre-2, safeguard 2).
     The text is extracted mechanically with a pinned tool, so the message
     cannot affect it.
- AI use: the cause was traced with AI assistance (Claude Code) from the
  template and from mechanical checks of the two worksheets with annotation
  text masked.
- Correction (2026-12-22): "Fix" above says the plain-text format was applied
  to the annotator's unsealed sheets. In the chen2026 sheet it was applied
  only to the cells the annotator then filled; its `cited_evidence` column,
  and all four columns of the boivin2026 sheet, kept the old format.
- Outcome of consequence 1 (2026-12-22):
  - boivin2026: the sheet was not edited. `mendelian_segregation`,
    `exact_variant` and `genetic_background_considered` apply to none of its
    items.
  - chen2026: these three columns are filled on every item they apply to
    (GE-1 for the first two, GE-2 to GE-7 for the third). In the same
    8-minute `correction` sitting the annotator also made edits beyond the
    four columns the study lead had asked about: `penetrance` and
    `environmental_factors` filled on GE-2 to GE-7, `penetrance` cleared on
    GE-1, and `notes_uncertainties` revised on GE-2. The `Omitted Dimensions`
    tab went from three rows to one, after the study lead asked for notes
    about the dropdown error to be removed.
  - Both papers: `cited_evidence` is blank on every item. Asked whether that
    was correct or another worksheet fault, the annotator confirmed on
    2026-12-22 that blank is correct.
- AI use (2026-12-22): Claude Code compared the sheets before and after the
  corrections with annotation text masked, then exported, converted and
  validated the final versions. While the converted files were being checked,
  the opening lines of the first candidate extension of each paper appeared
  in its output. Both canonical texts had been hashed by then.

## D-pre-5 (2026-12-29): Converter wrote the TRUE/FALSE fields in a varying order

- Fault: the worksheet converter, version 2.0, wrote the four boolean fields
  of an evidence item (`mendelian_segregation`, `exact_variant`,
  `genetic_background_considered`, `cited_evidence`) in an order that changed
  from run to run. It held their names in a Python set, and the order of a
  set of strings differs between Python processes. For an item with two or
  more of these fields, the same export therefore did not always give the
  same bytes. Protocol §8.2 says the converter creates YAML
  deterministically. Version 2.0 did not meet this at the level of bytes,
  although every file it wrote records `deterministic: true`. The fault was
  found on 2026-12-29, when the sealed ramkhalawan2026 export was converted
  again to check the seal: 12 runs with different hash seeds gave 8
  different files.
- What did not vary: the values. Every run gave the same content once the
  YAML was parsed, and the same `effort.csv` byte for byte. The order of the
  keys of a YAML mapping carries no meaning, and the validator reads fields
  by name.
- Fix (2026-12-30): the names are held in a tuple, in worksheet column order,
  and the fields are written in that order. The converter version is now
  2.1, so the provenance of a file shows which converter wrote it. A test
  converts one worksheet in separate Python processes with different hash
  seeds and requires identical bytes. The converter is frozen at the study
  tag (§4, item 9); this change is made before the tag.
- Papers affected: the four sealed H0 files, all written by version 2.0.
  - chen2026 (S-3) has one item with two or more of these fields, and
    ramkhalawan2026 (S-4) has six. Converting either export again with
    version 2.0 can give a YAML that differs from the sealed one in more
    than the conversion date. It did so in 8 of 12 runs for chen2026 and in
    11 of 12 for ramkhalawan2026.
  - marques2025 (S-1) and boivin2026 (S-2) have no such item. For them
    version 2.0 gives the sealed bytes on every run, apart from the
    conversion date.
- Consequences:
  1. No sealed file is changed. The hashes in `study/SEALS.md` are hashes of
     the stored files and remain valid.
  2. A sealed YAML is checked against its sealed export by parsed content,
     not by bytes (`docs/WORKSHEET_SOP.md`, "Sealing"). On 2026-12-30 each of
     the four sealed exports was converted again 12 times with version 2.0
     and 12 times with version 2.1, each run with a different hash seed.
     Every run gave the content of the sealed YAML, apart from the
     conversion date and the converter version, and an `effort.csv`
     identical to the sealed one.
  3. Later passes are converted with version 2.1. A text comparison of a
     later YAML with the H0 of the same paper can show these fields in a
     different order for chen2026 and ramkhalawan2026; that is not a change
     made by the annotator.
- AI use: Claude Code found the fault while checking the S-4 seal, made the
  fix and ran the re-conversions. They wrote copies of the sealed exports
  and of the converted files to a scratch directory outside the repository,
  deleted afterwards. The checks printed counts, dates and converter
  versions, and no annotation content.

## D-pre-6 (2026-12-30): The annotator records the printed page number

- Rule: `protocols/PROTOCOL.md` §4.1 defines `page` as "the page number in
  the source PDF (1-indexed)", that is, the position of the page in the PDF
  file. The AI annotation instructions apply this definition
  (`protocols/PROTOCOL_AUTONOMOUS.md` §3.4), and the four AI exemplars of
  the evaluation protocol (§4, item 3) record positions.
- What happened: in the sealed H0 of marques2025 (S-1), boivin2026 (S-2) and
  chen2026 (S-3), every `page` value is the number printed on the journal
  page. The annotator confirmed this for boivin2026 and chen2026 on
  2026-12-22. In ramkhalawan2026 (S-4) the printed number and the position
  are the same on all 12 pages.
- Cause: the worksheet, which is what the annotator fills in, does not
  repeat the definition. Its hint for the column reads "Page of the PDF
  where the anchor phrase appears", and its `ReadMe` tab asks for the quote
  "and its page number". The printed number is a possible reading of both.
  The definition is in `protocols/PROTOCOL.md`, which §7 has the annotator
  study before Stage 1. The worksheet's `Example` tab and the corpus
  annotations show positions (pages 3 and 10 for Jossin 2017, which is
  printed on pages 481 to 495), but nothing says so where the value is
  entered.
- Conversion: PDF position = recorded page minus the paper's offset.
  - boivin2026: 516. The extracted text of PDF pages 1 to 13 holds the
    printed numbers 517 to 529, and all 32 H0 values lie within that range.
    Pages 14 to 27 hold no printed number.
  - chen2026: 1583. PDF page 1 is a cover page outside the printed
    numbering, and the extracted text of pages 2 to 20 holds the printed
    numbers 1585 to 1603. The page labels of this PDF are one higher than
    the printed numbers, so the labels in `study/canonical/chen2026.json`
    do not give the conversion.
  - ramkhalawan2026: 0.
  - marques2025: not yet known. The paper has no canonical text record. All
    eight `page` values of its H0 lie within the printed range of the
    article, 323 to 333. The offset is added to this entry when the text is
    extracted.
- Decision by the study lead (2026-12-30):
  1. No sealed file is changed.
  2. The annotator is given no instruction about page numbering before all
     H1 files are sealed. The remaining H0 passes and the self-reviews are
     therefore expected to record the printed number as well, so a `page`
     that differs between the H0 and the H1 of a paper is a change the
     annotator made.
  3. The analysis works with PDF positions. A script converts a printed
     page number with the paper's offset in the copies prepared for the
     provenance-blind comparison of §11.1, before the study lead receives
     them, because a printed number would show that a file comes from a
     manual pass. Spans are located by their key phrase; §11.2 uses the page
     only to choose between occurrences of a phrase that is found more than
     once. After the conversion, a manual file and an AI file that cite the
     same page hold the same value, so the difference between the two
     numbers is not a disagreement and is not coded (§11.5).
  4. The ledger entry of each sealed manual pass states which number its
     `page` values hold and gives the paper's offset. S-2, S-3 and S-4
     already do; their offsets were checked against the printed numbers in
     the canonical text on 2026-12-30 (see AI use). S-1 does not: its
     offset is recorded in this entry, and the ledger entry is not edited.
- Open, to be settled before the study tag. A ruling on how reviewers read
  `page`, and on how page flags and page edits are counted, can go in
  `study/RULINGS.md`, which is supplied to every review route (§4). The
  annotator is not shown such a ruling before all H1 files are sealed
  (decision 2).
  1. Interactive review (RI) reads H1. In a paper whose offset is not 0, a
     reviewer that takes the `page` values of H1 as PDF positions would
     flag every one of them, and `protocols/REVIEW_PROTOCOL.md` §2.2.1
     makes a wrong page a blocking defect. The flags and the edits that
     follow would enter the review outcomes of §11.6, including the flag
     acceptance rate of primary endpoint E3.
  2. Human review (RH) runs the other way. The AI draft records PDF
     positions, and the annotator, who records printed numbers, may change
     them.
  3. The files that RI and RH produce can hold either number, or both in
     one file. So can a washout re-annotation made after the annotator has
     been told of the difference. How the conversion of decision 3 treats
     such a file, and a value that is not a printed number (boivin2026 has
     pages without one), is not decided. In marques2025, boivin2026 and
     chen2026 the printed range lies far above the PDF positions, so a
     value shows which number it is. That need not hold for a later paper.
- Open at release (§13): the study annotations are merged into
  `annotations/`, where `page` is a PDF position. Whether the manual files
  are converted for the release, or published with their offsets, is not
  decided.
- AI use: Claude Code found the convention while it checked the boivin2026
  and chen2026 worksheets, with annotation text masked, before their seals.
  On 2026-12-30 it checked the offsets of boivin2026, chen2026 and
  ramkhalawan2026 against the page numbers in the extracted text, and
  counted the `page` values of each sealed H0 that lie within the printed
  range of the article. The checks printed counts and page positions, and
  no annotation content.
