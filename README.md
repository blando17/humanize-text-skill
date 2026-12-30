# HUMANIZE TEXT
### A Claude skill for natural, human-sounding writing

> **Less robotic. More human. Without losing meaning.**

A Claude skill that rewrites stiff, AI-sounding text so it reads like a person wrote it — while preserving every fact, number, and citation.

Swapping synonyms isn't enough. This skill approaches rewriting differently: it builds around one running example, gives the narrator a point of view, varies sentence length, and moves away from textbook templates and predictable stock phrases.

---

## 01 / TEST RESULTS

Evaluated using **QuillBot AI Detector** (model v7.1.0, December 2026).

| DRAFT | AI SCORE |
|:--|--:|
| Backpropagation notes — AI phrases removed, neutral textbook tone retained | 41% |
| Backpropagation notes — Full method | **0%** |
| Black hole notes — AI phrases removed, textbook template retained | 42% |
| Black hole notes — Full method | **0%** |
| Metaheuristic optimization notes — Full method, first attempt | 7% |

### Understanding the results

This is a small test covering three topics, one detector, and one model version.

AI detectors can disagree with each other and change over time. Results on your own writing may therefore be different.

The complete test table and published research behind the method are available in [`research.md`](humanize-text/references/research.md).

---

## 02 / INSTALLATION

Download or clone this repository first.

### Claude Code

From the repository folder, copy the skill into your personal skills directory:

```bash
mkdir -p ~/.claude/skills
cp -r humanize-text ~/.claude/skills/
```

### Claude App

1. Locate the inner `humanize-text` folder — the one containing `SKILL.md`.
2. Zip that folder.
3. Upload it as a custom skill in settings, if your plan and organization allow it.

---

## 03 / USING THE SKILL

Paste or attach your text and describe how you want it rewritten.

**Example prompts**

```text
"Humanize this paragraph"

"Make these notes sound less like AI,
keep it formal"

"Rewrite this LinkedIn post so it
sounds natural"
```

### What you receive

- **Rewritten text** — A more natural version that preserves the original meaning and factual details.
- **Change summary** — A short list explaining what changed.
- **Detector score** — Included only when an actual measurement has been performed.

---

## 04 / LOCAL SIGNAL CHECKER

The included `ai_signals.py` script checks a draft for surface-level signals associated with higher AI detector scores.

It looks for:

- Even sentence lengths.
- Dense academic vocabulary.
- Stock phrases.
- Stacked definitions.
- Leftover Markdown.
- Other writing patterns that may need attention.

**Requirements:** Python 3. No packages. No network connection.

### Run the checker

```bash
python3 humanize-text/scripts/ai_signals.py draft.txt
```

For JSON output:

```bash
python3 humanize-text/scripts/ai_signals.py --json draft.txt
```

### Understanding the output

The script prints a rough **0–100 risk estimate** and identifies paragraphs that may need revision.

This is a hand-tuned estimate intended for comparing drafts. It is not a QuillBot score and must not be reported as one.

---

## 05 / PROJECT STRUCTURE

```text
humanize-text/
│
├── SKILL.md
│   └── The instructions Claude follows
│
├── references/
│   └── research.md
│       └── Test data and research notes
│
└── scripts/
    └── ai_signals.py
        └── Local signal checker
```

### A note on self-containment

`SKILL.md` also contains copies of the research notes and the script, allowing the skill to work independently.

If you edit one copy, remember to update the other.

---

## 06 / RESPONSIBLE USE

No tool can guarantee a particular AI detector score.

If you're submitting graded work, check your course's policy on AI use first.

The goal is to improve writing quality and make communication more natural, not to promise detector evasion.

---

## 07 / CREDITS & REFERENCES

This project draws on existing research and writing resources:

1. [Signs of AI writing — Wikipedia](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
2. [Who Can You Hide Behind? Author-Conditioned Style Transfer and the Evasion of a Commercial AI-Text Detector](https://arxiv.org/abs/2611.20158)
3. [Why AI Detection Fails for Academic Integrity](https://arxiv.org/abs/2608.11256)
4. [DAMAGE: Detecting Adversarially Modified AI Generated Text](https://arxiv.org/abs/2501.03437)
5. Academic Word List — Averil Coxhead.

*Not affiliated with Anthropic, QuillBot or Wikipedia.*

---

## 08 / LICENSE

Distributed under the [MIT License](LICENSE).

---

<div align="center">

### WRITE NATURALLY.
### KEEP THE MEANING.

*Better writing isn't about sounding sophisticated.*
*It's about sounding like yourself.*

</div>
