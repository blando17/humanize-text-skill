# Research notes behind humanize-text

## Live QuillBot tests (model v7.1.0, Dec 2026)

| Draft | Words | QuillBot AI % | Notes |
|---|---|---|---|
| Backprop: AI patterns removed, neutral textbook tone | ~566 | 41 | flagged "technical language and jargon", "neutral tone" |
| Backprop: student voice, cat-photo scenario, uneven rhythm | 606 | 0 | |
| Same + `###`/`**` Markdown, LaTeX, "Term: definition" exam list | 780 | 16 | only the Markdown, LaTeX and list lines flagged |
| Same with plain headings, inline Unicode equations, list as sentences | 775 | 0 | |
| Backprop: formal, no first person, same scenario and rhythm | 295 | 0 | |
| Black hole notes: patterns removed, light voice, but textbook template, no running scenario, topic clichés | 692 | 42 | flagged "technical language and jargon", "predictable structure"; intro and formation paragraphs and the numbered headings highlighted |
| Black hole notes rewritten with the full method: one running scenario (follow one star, drop a probe), narrator, specific facts (S2 16-year orbit, 30 km horizon, LIGO 2015), descriptive headings, clichés removed | 771 | 0 | 0% AI-generated, 0% AI-refined, 100% human; confirmed by the user's own scan |
| Metaheuristic optimization notes (first attempt, full method): running example of a courier visiting 20 cities (about 6 × 10¹⁶ routes), narrator, algorithm creators and dates, "no free lunch" theorem, lists and terms table turned into sentences | 797 | 7 | 7% AI-generated, 0% AI-refined, 93% human; local pre-check gave 6 |

Takeaway: the method generalised across three topics (backpropagation, black holes, metaheuristic optimization): 0%, 0% and 7%, the last on the first attempt. Voice plus a running concrete scenario plus plain formatting gave 0%. Pattern removal alone, or a light voice over an encyclopedic template, gave about 40%.

## Published findings

- **QuillBot and Scribbr** share one engine (Scribbr wraps QuillBot's detector). QuillBot says it is a custom-trained model that also targets paraphrased AI text and AI rewrites. That is why synonym swapping fails.
- **Author-conditioned style transfer** (arXiv 2611.20158, 991 texts, QuillBot detector): rewriting in a named author's style cut the mean score from 67.9% to 11.2% and the median from 100% to 0%. Rewrites modelled on authors who write personal or conversational prose all scored 0%. Rewrites modelled on authors who mostly write expository prose about science, ideas or policy stayed detectable (about 50%+).
- **Detector features** (arXiv 2608.11256; Pangram and GPTZero): AI scores rise with the long-token ratio (10+ characters) and Academic Word List density, and fall with numeric and symbol token ratios. A humanizer that evaded detection cut the long-token ratio from 0.184 to 0.138, AWL from 0.157 to 0.121, and type-token ratio from 0.700 to 0.605. Sentence fragmenting was not the main driver.
- **Humanizer audit** (DAMAGE, arXiv 2501.03437, 19 tools): tools either swap synonyms (QuillBot), restructure sentences and paragraphs with an LLM, split sentences into single clauses, or shift register. Low-quality tools leave artifacts that are themselves detectable: fake citations, junk strings, typos, misused words, unnatural single-clause splits, and personal pronouns not in the original. The best tools make subtle, meaning-preserving changes.
- **Perplexity and burstiness**: QuillBot's own explainers say detectors weigh word predictability (perplexity) and sentence-level variation (burstiness). Low values in both suggest AI.

## Local signal checker calibration

`scripts/ai_signals.py` is a hand-fit heuristic over these features. It is not a model of QuillBot. On the drafts above it ranks the 41/42/16% drafts above most 0% drafts, but it under-rates neutral-tone drafts with no Markdown. Drafts scoring under about 10 on it have scored 0–7% on QuillBot three times out of three (pre-check 4 gave 0%, pre-check 6 gave 7%). Use it to find weak paragraphs and compare drafts, never as a score to report.
