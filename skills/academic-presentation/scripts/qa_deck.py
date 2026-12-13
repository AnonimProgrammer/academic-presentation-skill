"""Automated checks for an institutional presentation.

Usage: python qa_deck.py deck.pptx [--min-slides N] [--max-slides M]
Checks: slide count, status labels, density (text items per slide),
body text size (14 pt minimum, footers 12 pt), consecutive repeated table
layouts, action titles (topic labels are flagged), title size consistency,
closing slide (not "Thank you"), and a references slide that exists when
slides carry source footers.
Always prints the titles in order: read them alone for the ghost-deck test.
Exit code 1 if any check fails.
"""
import argparse
import re
import sys
from pptx import Presentation

STATUS_WORDS = ["unverified", "not opened", "todo", "lorem", "[insert", "to check"]
REF_WORDS = ("reference", "bibliograph", "sources", "works cited")
CLOSING_BAD = ("thank you", "thanks", "questions", "q&a", "q & a", "the end")
MIN_TITLE_WORDS = 5   # a full-sentence takeaway is rarely shorter
MAX_TITLE_WORDS = 28  # longer than two lines on a slide


def slide_title(slide):
    """Title = the title placeholder if present, else the first non-empty text."""
    try:
        if slide.shapes.title is not None and slide.shapes.title.text_frame.text.strip():
            return slide.shapes.title.text_frame.text.strip()
    except Exception:
        pass
    for sh in slide.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip():
            return sh.text_frame.text.strip().split("\n")[0]
    return ""


def title_size(slide):
    for sh in slide.shapes:
        if sh.has_text_frame:
            for p in sh.text_frame.paragraphs:
                for r in p.runs:
                    if r.text.strip():
                        return r.font.size.pt if r.font.size else None
    return None


def is_ref_title(title):
    t = title.lower()
    return any(w in t for w in REF_WORDS) and len(t.split()) <= 4


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("deck")
    ap.add_argument("--min-slides", type=int, default=18)
    ap.add_argument("--max-slides", type=int, default=22)
    ap.add_argument("--min-items", type=int, default=3)
    args = ap.parse_args()

    prs = Presentation(args.deck)
    problems = []
    n = len(prs.slides)
    if not (args.min_slides <= n <= args.max_slides):
        problems.append(f"slide count {n} outside {args.min_slides}-{args.max_slides}")

    prev_sig = None
    titles = []
    title_sizes = []
    has_source_footer = False
    ref_slide_index = None

    for i, slide in enumerate(prs.slides, 1):
        texts, sizes = [], []
        for sh in slide.shapes:
            if sh.has_text_frame:
                for p in sh.text_frame.paragraphs:
                    if p.text.strip():
                        texts.append(p.text.strip())
                    for r in p.runs:
                        if r.font.size and r.text.strip():
                            sizes.append((r.font.size.pt, r.text.strip()[:40]))
            if sh.has_table:
                for row in sh.table.rows:
                    for c in row.cells:
                        if c.text.strip():
                            texts.append(c.text.strip())
        blob = " ".join(texts).lower()
        for w in STATUS_WORDS:
            if w in blob:
                problems.append(f"slide {i}: status text '{w}'")

        title = slide_title(slide)
        titles.append(title)
        if any(t.lower().startswith("sources:") or t.lower().startswith("source:") for t in texts):
            has_source_footer = True
        if is_ref_title(title) and ref_slide_index is None:
            ref_slide_index = i

        # density: ignore the title (first text) and footers (starting 'Sources:')
        body = [t for t in texts[1:] if not t.lower().startswith(("sources:", "source:"))]
        if i > 1 and i != ref_slide_index and len(body) < args.min_items:
            problems.append(f"slide {i}: only {len(body)} content item(s); merge, expand or cut")
        for size, snippet in sizes:
            if size < 12:
                problems.append(f"slide {i}: text {size} pt below 12 pt ('{snippet}')")
            elif size < 14 and not snippet.lower().startswith(("sources", "example", "source")) and len(snippet) > 25:
                problems.append(f"slide {i}: body text {size} pt below 14 pt ('{snippet}')")

        # action title: title slide (1) and references slide are exempt
        if i > 1 and not is_ref_title(title):
            words = len(re.findall(r"\w+", title))
            if words < MIN_TITLE_WORDS and not title.rstrip().endswith("?"):
                problems.append(f"slide {i}: title '{title}' looks like a topic label; write the takeaway as a sentence")
            elif words > MAX_TITLE_WORDS:
                problems.append(f"slide {i}: title has {words} words; sharpen it to two lines")
        if i > 1 and not is_ref_title(title):
            sz = title_size(slide)
            if sz:
                title_sizes.append((i, sz))

        # rough layout proxy: table/shape counts; flag identical signature on consecutive slides
        layout_sig = (sum(1 for s in slide.shapes if s.has_table), sum(1 for s in slide.shapes if s.has_chart if hasattr(s, "has_chart")))
        if prev_sig is not None and layout_sig == prev_sig and layout_sig[0] > 0:
            problems.append(f"slide {i}: same table layout as previous slide")
        prev_sig = layout_sig

    # title size consistency across content slides
    if title_sizes:
        common = max(set(s for _, s in title_sizes), key=[s for _, s in title_sizes].count)
        for i, s in title_sizes:
            if abs(s - common) > 0.5:
                problems.append(f"slide {i}: title size {s} pt differs from the usual {common} pt")

    # closing slide and references slide
    if ref_slide_index is None:
        if has_source_footer:
            problems.append("no references slide, but slides carry source footers")
    else:
        if ref_slide_index != n:
            problems.append(f"references slide is slide {ref_slide_index}; it should be the last slide")
    last_content = n - 1 if ref_slide_index == n else n
    if last_content >= 1:
        closing = titles[last_content - 1].lower()
        if any(closing.startswith(w) or closing == w for w in CLOSING_BAD):
            problems.append(f"slide {last_content}: ends on '{titles[last_content - 1]}'; end on the conclusions or decisions slide")

    print("Titles in order (ghost-deck test: read them alone, they must tell the argument):")
    for i, t in enumerate(titles, 1):
        print(f"  {i:>2}. {t}")
    print()

    if problems:
        print(f"{n} slides. {len(problems)} issue(s):")
        for p in problems:
            print("  -", p)
        sys.exit(1)
    print(f"{n} slides. All checks passed. Still read the titles above for the ghost-deck test.")


if __name__ == "__main__":
    main()
