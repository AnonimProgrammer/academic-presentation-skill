---
name: "academic-presentation"
description: Build research-based institutional presentations as .pptx files for any subject (history, science, humanities, engineering, business, economics, accounting, finance, law, public policy) for universities, companies, committees and public bodies. Produces 18–22 slides with verified sources, native editable charts and tables, varied layouts, and a style adapted to the subject. Use whenever the user asks for a presentation, slide deck, PowerPoint, lecture or seminar slides, a defence, a course or business-fundamentals deck, or a briefing for a teacher, board, committee or client, even if they do not say "skill" or name a file format. Also use to revise an existing deck's content, structure or sources. Do NOT use for a single image, a poster, a Word report or a spreadsheet.
---

# Institutional presentations

One process for every subject. The fixed rules below never change. The style, visuals and depth adapt to the subject through the profile in `references/subject-profiles.md`.

## Fixed rules (all subjects)

- **Slide count:** 18–22 unless the user gives a number. If the user's number falls outside the range, do what they ask and say so in the plan.
- **Research first:** every factual claim is verified against a source actually read. Name the source on the slide.
- **No invented material:** no made-up titles, dates, DOIs, quotations or attributions. If a claim cannot be verified, it does not go on a slide.
- **No status labels on slides:** never write "unverified", "not opened" or "to check". Research the claim or remove it.
- **Paraphrase by default:** short exact quotes only when the wording matters, always attributed.
- **Fair treatment of positions:** where experts disagree, present each position with its named source.
- **Confirm the plan before building:** show the outline and wait for approval. For revisions, list changes first.
- **No Q&A or speaking script unless asked:** those are separate deliverables.
- **Varied layouts:** no layout on two consecutive slides, and no single layout across most of the deck.
- **Varied block styling:** vary how content blocks look across the deck, not only how they are arranged. Mix card panels, outlined boxes, filled bands, side-accent bars, numbered markers, chevrons, callouts, quote blocks, and plain text with a divider line. Do not reuse the same box style (same shape, fill, border, corner radius) on more than two consecutive slides, and do not make one block style the default for the whole deck. Variation is in block form only: fonts, theme colours and title position stay consistent.
- **Accurate, careful content placement:** every piece of content goes in the block where it belongs. Put the slide's single message in the title, supporting points in the body, evidence and numbers next to the visual they explain, and the source in the footer. Do not put a point in a block whose heading it does not match, do not split one idea across unrelated blocks, and do not leave a block half-filled or overlapping its neighbours. Before building, write for each slide which content goes in which block, and check it against the outline.
- **Theme:** if the user names colours, a palette, a brand or a theme, use it. If not, pick the best-fitting theme from the Themes table, name it with a one-line reason in the plan, and let the user change it at approval. Use one theme for the whole deck and every rebuild.
- **Professional finish:** consistent title position and size, readable text (12 pt minimum for footers and captions, 14 pt minimum for body text), margins of at least 0.5 in.
- **Minimum content per slide:** at least three points, or one point plus a concrete example. A slide with less than that is merged, expanded, or cut (see the density check in QA).
- **Numbers only when verified:** a number-led layout (`kpi_row`, headline figures) is used only when every figure on it comes from a source read in the research log. Otherwise use a text-based layout.
- **Sources follow verified claims:** a slide that states a verified claim gets a source footer. General course concepts (definitions, standard frameworks) may stay uncited. If a reference the user supplied cannot be found, say so and ask for its details. Do not guess the author, title or chapters.
- **Action titles:** every content slide's title is a full sentence that states the takeaway, in one or two lines (for example "Demand is inelastic at P = 20, so a price rise increases revenue"), not a topic label ("Elasticity"). Exceptions: the title slide, the references slide, and a question slide where the question is the message. Read "Narrative" below.
- **Ghost-deck test:** the titles read alone, in order, tell the whole argument. Run it on the outline before building and again on the finished deck.
- **One argument, one spine:** choose a narrative spine in the plan (see Narrative). Every slide has one job in it.
- **Closing slide:** the last content slide states the conclusions, decisions or next steps and stays on screen for discussion. Never end on "Thank you", "Questions?" or a blank slide. The references slide may follow it.
- **References slide:** a final slide lists every source cited in the deck, in one consistent format. Every source on it is in the research log, and every footer source appears on it.
- **Charts say what to see:** each native chart or table has the key finding marked on it (highlighted bar, labelled point, callout) and a one-line "so what" next to it. One main exhibit per slide.

## Workflow

1. **Intake.** Confirm the audience, the central question, the slide count, the language and level, and any sources the user supplies (treat these as leads to verify). Ask at most two questions, and only for what the brief does not already answer.
2. **Subject profile and theme.** Read `references/subject-profiles.md` and pick the profile that matches the subject. A deck can blend profiles (e.g. economics with a history section). Choose the theme (see Themes). State the profile, the theme and the key choices of depth, visuals and layout in the plan.
3. **Research.** Find primary and authoritative sources. Keep a research log in working notes: claim, source, and what the source says. Check every bibliography entry against the log.
4. **Outline.** First choose the spine (see Narrative). Then slide by slide: number, action title (the slide's single message as a full sentence), layout, visual, key finding to mark on it, source. Run the ghost-deck test on the titles and fix the logic before showing the outline. Get approval.
5. **Build.** Use `scripts/deck_helpers.py`. Start with `new_deck()`, then `title_slide()` and `new_slide()` for each slide, with `source=` and `notes=` arguments. Keep the build script in `/home/claude` so rebuilds are one run. Save the final file to `/mnt/user-data/outputs/`.
6. **QA.** Run `python scripts/qa_deck.py <deck> --min-slides N --max-slides M` and the manual checks below.
7. **Share and hand over.** Call the file-presenting tool with the saved path. A file that is saved but not presented cannot be opened on mobile, so this step is required. Then reply in one or two sentences: slide count, research scope, and any real limits (for example, no photos of real people, a layout not visually checked, or fonts substituted in the preview).

## Helper library

`scripts/deck_helpers.py` provides:

- Structure: `new_deck`, `title_slide`, `new_slide`, `tb`, `panel`.
- Native charts: `xy_chart` (functions, step curves), `bar_chart` (comparisons, categories).
- Tables and diagrams: `table`, `timeline`, `process_flow`.
- Subject-specific blocks: `t_account` (accounting T-accounts), `kpi_row` (headline numbers), `formula_block` (one formula with a plain explanation).

Import with `sys.path.insert(0, "<skill>/scripts")`. Set the theme once per deck with `new_deck("light")`, `new_deck("navy")` or `new_deck("charcoal")`. For user-named colours or fonts, pass overrides, for example `new_deck("light", accent="7A1F3D", title_font="Georgia")`. Do not change colours or fonts per slide. Vary block styling (see Layout variety) within the one theme.

## Themes

| Theme | Look | Best fit |
|---|---|---|
| `light` | White background, dark text, blue accent | Humanities, mathematics, law, accounting, theses and defences, decks that will be printed. Also the choice when nothing else clearly fits |
| `navy` | Dark navy background, light-blue accent | Natural sciences, engineering, technology, finance |
| `charcoal` | Charcoal and green, warm accent, serif titles (`references/style-green-charcoal.md`) | Business, entrepreneurship, sustainability, economics, public policy |

Audience and setting outrank subject: for print or a bright room, use `light`.

## Narrative

A deck is one argument, not a collection of topics. Settle this before choosing layouts.

**Spine.** Pick one and state it in the plan:

- **Situation, complication, resolution.** What is established, what is missing or contested, what the deck concludes. Default for lectures, seminars and defences.
- **Funnel and answer.** Broad context, then the specific gap, the approach, the findings, the implications. For research-based or technical decks.
- **Answer first.** Conclusion or recommendation on slide 2, then the evidence for it. Default for boards, committees, clients and any time-pressured audience: they decide in the first minutes and read the rest to check.

**Central question.** State the question or the claim the deck answers on slide 2 or 3 at the latest (on slide 2 for Answer first, as the conclusion). Do not bury it.

**Action titles.** The title is the takeaway.

| Topic label (avoid) | Action title (use) |
|---|---|
| Results | Revenue grew 12% while costs held flat |
| Literature | Prior work leaves the causal mechanism unexplained |
| The ledger | Every transaction is recorded twice, so debits always equal credits |
| Options | Option B costs more but is the only one that meets the deadline |

If the claim is too long for two lines, the point is not sharp enough. Sharpen it or split the slide.

**Ghost-deck test.** Copy the titles into a list and read only them. They must tell the argument from first to last, and each title must make the next one feel like a consequence. A slide that could sit anywhere in the deck without loss is misplaced or should be cut. Fix the outline, not the layout.

**One job per slide.** If a slide does two things, split it. If a slide would be thin, merge it into its neighbour (the density rule still applies).

**Exhibits.** A chart or table earns its place by supporting the title. Cover the exhibit: if the title still stands alone, the exhibit may not be needed. Cover the title: if the takeaway is not obvious from the exhibit, add a marked finding and a one-line "so what". Show trends and comparisons as charts; keep tables for exact values. A reader who gets the deck as a PDF, with no presenter, should still get the point from each slide.

**Closing.** End on the conclusions slide (2 to 4 numbered takeaways, or the decision requested and next steps, plus a contact line when the user gives one). Then the references slide.

**Audience language.** For mixed or international audiences, avoid idioms, define each acronym at first use, and use short direct sentences. Do not rely on colour alone to carry meaning: add a label or shape.

## Layout variety

Assign each slide a layout before building. Options: title; question slide (one large statement); two-column text panels (at most three in a deck); card panels (three or four short cards); native chart with a reading panel; table; timeline; process flow; key formula with explanation (`formula_block`); headline numbers (`kpi_row`, only with verified figures); T-account pair (`t_account`); conclusions slide (numbered takeaways or decision and next steps); bibliography list (references slide).

Block styling is varied as well as layout: assign each slide a block style (for example card, outlined box, filled band, accent bar, numbered marker, callout, plain text with divider) in the outline, and check that no style repeats on more than two consecutive slides.

Rules: no layout on two consecutive slides, no more than two tables in a deck, and no single layout on more than a third of the slides. Record each slide's layout in the outline, so the variety can be checked before the build.

Visuals must carry information. No clip-art or decorative stock photos. Charts must be native, labelled and consistent with the worked example on the slide.

## Explaining difficult material

For each concept, give: the precise academic definition; a plain-language version that does not change the meaning; one concrete example with numbers; one visual. Show every formula with a line explaining what each symbol means.

## QA checklist

1. `python /mnt/skills/public/pptx/scripts/office/validate.py <deck>` passes, if that validator is available.
2. Slide count is inside the agreed range.
3. Every number in every chart, table and worked example matches the formula on the slide. Recompute them.
4. Every factual claim has a source on its slide; every cited source appears in the bibliography.
5. Search the deck text for "unverified", "not opened", "TODO", "lorem", "[insert", "to check".
6. Density: each slide has at least three text items, or one item plus an example (`qa_deck.py` reports slides below this).
7. Body text is at least 14 pt; footers and captions at least 12 pt (`qa_deck.py` checks this).
8. Titles share the same position and size across slides.
8c. Ghost-deck test passes: `qa_deck.py` prints the titles in order. Read them alone and confirm they tell the argument.
8d. Titles are action titles (full-sentence takeaways), apart from the title slide and the references slide. `qa_deck.py` flags titles that look like topic labels.
8e. The central question or the answer is on slide 2 or 3. The last content slide is the conclusions slide, not "Thank you". A references slide follows it and matches the footers.
8f. Each chart or table has its key finding marked and a one-line "so what".
8a. Content placement: each point sits in the block that matches its heading, nothing overlaps or overflows, no block is left half-empty, and the placement matches the per-slide plan.
8b. Block styling varies across the deck (no box style on more than two consecutive slides), and every slide uses the theme approved in the plan.
9. Render to images and inspect each slide for overflow, overlap and legibility, if the environment allows. Check that the fonts named in the theme are installed in the render environment. If a font is substituted, tell the user that the preview may differ from PowerPoint.

## Common mistakes

- Under-delivering on slide count without flagging it first.
- Putting status labels on slides.
- Inventing a title, date or attribution to fill a gap.
- One layout repeated across the deck.
- The same box style on every slide, even when the layouts differ.
- Ignoring a theme the user named, or changing the theme without saying so.
- Placing content in the wrong block, or crowding it so blocks overlap.
- Using the style of one subject for another (e.g. dense prose for an accounting walkthrough, or a stylised chart with no axis labels for a statistics deck).
- Unchecked arithmetic in ledgers, charts and worked examples.
- Building before the outline is confirmed.
- Saving the file without presenting it, so the user cannot open it.
- Filling a layout with thin content (one or two lines on a whole slide) instead of merging or expanding it.
- Using headline numbers before the figures are verified.
- Guessing the details of a reference the user supplied that cannot be found.
- Topic-label titles ("Results", "Overview") that make the deck read as a list of headings.
- Covering the whole subject instead of one argument; move the rest out or cut it.
- Ending on "Thank you" or "Questions?" instead of the conclusions.
- A chart with no marked finding, so the reader has to hunt for the point.
- Pasting a figure from a source instead of rebuilding it as a native chart with readable labels.
- No references slide, or a references slide that does not match the footers.

## Lessons from real builds

These rules come from real builds reviewed slide by slide. Where they conflict with earlier sections, these win.

### Workflow
- **Research, then plan, then build.** Research first (verify each claim), show the user a change plan, and build only after approval. This applies to every rebuild too.
- **Ask for missing details, do not guess.** If a supplied textbook cannot be found, say so and ask for the author, ISBN, or chapters. Do not attribute content to it.
- **Use the user's maximum slide count.** If the user sets a maximum, stay within it, even if it is below the skill's default range.
- **Share the file as the last step** with the file-presenting tool. A saved file that is not presented is invisible to the user.
- **Rebuild the whole deck from one script** after a styling change. Patching a few slides by hand leaves mixed styles.
- **Pass the QA script** (`scripts/qa_deck.py`) and render the deck to images before handover. Read the contact sheet and fix overlaps, such as a closing line running into the footer.

### Content
- **Language level:** when the user specifies B1/B2, use short sentences, common technical terms, and a definition at first use.
- **Sources:** cite only verified claims, in a small footer on the slide. General concepts stay uncited. Mention a specific standard or paper only where it was checked, and sparingly, so the deck does not read like a standards document.
- **Examples:** label every example as an illustration. Do not invent measured results. Worked examples with made-up numbers are fine when they are labelled.
- **Speaking guide:** when asked, give a plan with timings, a short script per slide, worked examples for weak theory, and a term table linked to the user's background. Keep teacher questions out unless asked for separately.

### Layout and style
- Each slide needs at least three content items, or one item plus an example. Merge or expand thin slides.
- Use a section label and page number on every slide. Follow the theme approved in the plan. Vary block shapes (cards, bands, accent bars, callouts) instead of using rounded cards everywhere.
- Use a different layout from the previous slide. Use shapes that carry meaning (chevrons for sequence, a Venn for overlaps, a timeline for dates) instead of a row of identical boxes.
- Transparency on shapes can be set with an `a:alpha` element on the solid fill (see `alpha()` in `scripts/theme_helpers.py`).
- Check text fit in the preview. Keep body text at 14 pt or larger even in dense cards.

### Mistakes to avoid
- Saving the file without presenting it.
- Filling a slide with one or two lines and leaving it that way.
- Using headline numbers before the figures are verified.
- Placing a closing line where it collides with the footer.
- Patching a single slide without re-checking the whole deck.
- Mentioning the user's personal details (name, group code) in reusable skill files. Keep those in the deck only, when the user asks for them.