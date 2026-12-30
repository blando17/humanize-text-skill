# humanize-text

A Claude skill that rewrites stiff, AI-sounding text so it reads like a person wrote it, while keeping every fact, number and citation.

Swapping synonyms doesn't do much. This skill plans a rewrite around one running example, gives the narrator a point of view, varies sentence length, and drops the textbook template and stock phrases.

## Test results

Scores are from QuillBot's AI detector (model v7.1.0, December 2026).

| Draft | AI score |
|---|---|
| Backpropagation notes, AI phrases removed but neutral textbook tone | 41% |
| Backpropagation notes, full method | 0% |
| Black hole notes, AI phrases removed but textbook template kept | 42% |
| Black hole notes, full method | 0% |
| Metaheuristic optimization notes, full method, first attempt | 7% |

This is a small test: three topics, one detector, one model version. Detectors disagree with each other and change over time, so expect different numbers on your own text. The full table and the published research behind the method are in [research.md](humanize-text/references/research.md).

## Install

Download or clone this repo first.

**Claude Code:** from the repo folder, copy the skill into your personal skills folder:

```bash
mkdir -p ~/.claude/skills
cp -r humanize-text ~/.claude/skills/
```

**Claude app:** zip the inner `humanize-text` folder (the one containing `SKILL.md`) and upload it as a custom skill in settings, if your plan and organization allow it.

## Use

Paste or attach your text and ask, for example:

- "Humanize this paragraph"
- "Make these notes sound less like AI, keep it formal"
- "Rewrite this LinkedIn post so it sounds natural"

You get the rewritten text, a short list of what changed, and a detector score only if one was actually measured.

## Local signal checker

`ai_signals.py` checks a draft for the surface signals linked to higher AI scores: even sentence lengths, dense academic vocabulary, stock phrases, stacked definitions, leftover Markdown and so on. It needs only Python 3. No packages, no network.

```bash
python3 humanize-text/scripts/ai_signals.py draft.txt
python3 humanize-text/scripts/ai_signals.py --json draft.txt
```

It prints a rough 0–100 risk and marks the paragraphs to fix. That number is a hand-tuned estimate for comparing drafts. It is not a QuillBot score, so don't report it as one.

## What's inside

```
humanize-text/
├── SKILL.md                  the instructions Claude follows
├── references/research.md    test data and research notes
└── scripts/ai_signals.py     local signal checker
```

`SKILL.md` also contains copies of the research notes and the script, so it works on its own. If you edit one copy, update the other.

## Responsible use

No tool can guarantee a detector score. If you're submitting graded work, check your course's policy on AI use first.

## Credits

- [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), Wikipedia
- [Who Can You Hide Behind? Author-Conditioned Style Transfer and the Evasion of a Commercial AI-Text Detector](https://arxiv.org/abs/2611.20158)
- [Why AI Detection Fails for Academic Integrity](https://arxiv.org/abs/2608.11256)
- [DAMAGE: Detecting Adversarially Modified AI Generated Text](https://arxiv.org/abs/2501.03437)
- Academic Word List, Averil Coxhead

Not affiliated with Anthropic, QuillBot or Wikipedia.

## License

[MIT](LICENSE)
