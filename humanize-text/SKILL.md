---
name: "humanize-text"
description: Rewrite a paragraph or text the user attaches or pastes so it reads like natural human writing and scores low on AI detectors like QuillBot, using Wikipedia's Signs of AI writing patterns plus tested voice and burstiness techniques.
---

# Humanize text

Use this skill when the user attaches or pastes text on any topic and asks to make it sound human, natural, less like AI, or to lower an AI-detector score (QuillBot, Scribbr, GPTZero, Turnitin and similar). The target is **10% AI or lower on QuillBot**.

The method works on any AI text: essays, exam notes, reports, posts and emails. It comes from three sources:
- Wikipedia's "Signs of AI writing" guide (https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing).
- Published research on AI detectors and humanizer tools. Summary in Appendix A below.
- Live QuillBot tests (model v7.1.0, Dec 2026). Data in Appendix A below.

## Why text gets flagged (read this first)

QuillBot's detector is a trained classifier, not a word list. It also has a separate "AI-refined" category for paraphrased AI text, so **synonym swapping and light editing don't work**. Its highlight reasons name the real triggers: **"Technical language and jargon"**, **"Neutral tone"** and **"Predictable structure"**.

From the tests:
- **Textbook-style expository prose scored 41–42% even with every Wikipedia pattern removed.** A study of 991 rewrites scored by QuillBot found the same: rewrites in the style of authors who mostly write expository prose about ideas, science or policy stayed detectable. Rewrites in the style of authors who write personal or conversational prose scored 0%.
- **What scored 0–7%** (on three different topics: backpropagation 0%, black holes 0% after scoring 42% earlier, metaheuristic optimization 7% on the first attempt): the same facts told through one concrete scenario that runs through the piece (e.g. "show a fresh network a cat photo… it said 0.3 for cat"), a narrator with a stance, real numbers, and sentences of very uneven length.
- **Markdown and LaTeX symbols and "Term: definition" lists were flagged on their own**, even when the prose around them was clean. They pushed one draft from 0% to 16%.
- **The classic notes template got flagged as "predictable structure".** That template is Introduction → Formation → Types → Characteristics → Detection → Conclusion, with one even paragraph each. So were topic clichés ("point of no return", "not even light").
- **Research on other detectors:** higher scores correlate with more long words (10+ letters) and academic vocabulary. More numbers and symbols correlate with lower scores. A humanizer that evaded detectors cut long-word and academic-word ratios and *reduced* vocabulary variety. Fragmenting sentences was not what made it work.

## Steps

1. **Read the input.** If it's an attached file (.docx, .pdf, .txt), extract the text. List every fact, name, number, date, formula and citation. All must survive. Never invent facts. Any example, number or analogy you add must be accurate; check it if you're unsure.
2. **Plan before writing.** Jot down privately:
   - **Purpose and register**: exam notes, assignment, blog, LinkedIn, email or report. First person allowed?
   - **The through-line**: one concrete scenario, case or thought experiment that can carry most of the facts. Topic-agnostic examples:
     - follow one star from birth to collapse
     - walk one customer's order through the system
     - track one patient through the treatment
     - follow one rupee through the economy
     - trace one user request through the app
     - pick one real company or event as the running case
   - **Topic clichés**: list the 5–10 stock phrases every explainer on this topic uses (e.g. black holes: "not even light", "point of no return", "mysterious", "fascinating"). Ban them, except inside a definition the user must memorise word for word.
   - **Concrete specifics**: 4–8 real numbers, names, dates or cases you can add accurately (e.g. "S2 orbits the galaxy's centre every 16 years", "a 10-solar-mass horizon is about 30 km in radius").
3. **Rewrite from the plan, not sentence by sentence.** Use Layers 1–4 below. Keep length within about 15% of the original (up to 25% longer is fine if the original was very terse notes), and keep the same language.
4. **Run the local signal check** (no detector scans used). If `scripts/ai_signals.py` exists in the skill folder, use it. Otherwise write the code from Appendix B to `/tmp/ai_signals.py` exactly as given. Save the draft as `draft.txt` and run:
   `python3 /tmp/ai_signals.py draft.txt`
   It reports burstiness, long-word and academic-word ratios, voice, contractions, definition stacking, template headings, stock phrases, AI vocabulary, Markdown/LaTeX and chatbot leftovers. It also lists the paragraphs to fix and gives a rough 0–100 risk. Fix every "FIX ->" paragraph and every metric that misses its target, then re-run.
   - The risk number is only a pre-check. It ranks drafts roughly in line with QuillBot but **is not QuillBot's score**. Never report it as one.
5. **Verify on QuillBot if a browser is available** (see the verification loop). Otherwise, ask the user to scan it and send back the highlighted sentences.
6. **Deliver:**
   - **Rewritten text**, in a plain-text code block, ready to copy.
   - **Score**: the real QuillBot score if measured, otherwise say plainly "not checked on QuillBot". Mention the local pre-check result only as a pre-check.
   - **What I changed**: a short bulleted list.
   - One line telling the user to paste it as plain text and apply headings or bold with the editor toolbar.
   - If the user asks for several versions, label them (e.g. "Closer to original", "More casual", "Formal").

## Layer 1: Remove the AI patterns (Wikipedia list)

### Content
- **Inflated significance**: "plays a pivotal/crucial role", "a testament to", "lasting legacy", "broader landscape", "influenced discussions". Use a concrete fact, or cut.
- **Notability/media emphasis**: "featured in major outlets", "widely recognized". Name the source or drop it.
- **Superficial analysis**: "This highlights the importance of…". Cut it or say the specific thing.
- **Vague connections and attributions**: "closely associated with", "experts say", "it is widely regarded". Be specific or cut.
- **Formulaic conclusions**: "In conclusion", "Therefore X plays a crucial role", "Despite these challenges, the future looks promising", "continue to improve our understanding". End on a real point or open question.
- **Promotional tone**: "nestled", "breathtaking", "rich heritage", "stunning", "fascinating".

### Vocabulary (cut or replace when they cluster)
additionally, align with, boasts, bolstered, crucial, deep dive, delve, emphasizing, enduring, enhance, foster/fostering, garner, highlight (as a verb), interplay, intricate, key (as an adjective), landscape (abstract), meticulous, pivotal, robust, showcase, tapestry, testament, underscore, valuable, vibrant, seamless, comprehensive, leverage, multifaceted, dependable, prioritize, quietly, steady, universally, echoed, "matters", furthermore, moreover, notably. Grok-style: causal, empirical, correlate. One well-placed use is fine. Clusters are the problem.

### Grammar and structure
- "serves as / stands as / represents / marks" becomes "is". "boasts / features / offers" becomes "has".
- No "not just X, but also Y", "not X, but Y", "Y rather than X".
- Don't keep grouping things in threes.
- Almost no em dashes.
- No synonym-cycling to avoid repetition. Repeating a plain word is human.
- No paragraph-ending summary sentences.

### Chatbot leftovers (always delete)
"Certainly!", "I hope this helps", "Let me know…", knowledge-cutoff disclaimers, [placeholders], `oaicite`, `turn0search`, `utm_source=chatgpt.com`, and `images.openai.com` image links.

## Layer 2: Narrative and voice (the biggest lever)

1. **One through-line scenario.** Hang most facts on the scenario from your plan instead of stating them as free-floating definitions. For example, "Picture dropping a probe toward it. First it passes the accretion disk… then the photon sphere… then the horizon." Come back to the scenario at least three times.
2. **A narrator with a stance.** Someone is explaining this: a student, a teacher, a practitioner.
   - **First-person variant** (exam notes, essays, blogs, posts): 2–4 "I/we/you" moments. Examples: "The easiest way I found to understand X is…", "This part confused me until…", "you can't see it, so…".
   - **Formal variant** (reports, formal assignments): no "I", fewer contractions. Keep the scenario, the specifics and the rhythm. Use vivid, precise verbs ("little better than a coin toss", "collapse into one linear equation"). This also scored 0%.
3. **Explain why and what happens next.** Follow each fact with its cause or consequence ("Nothing is pushing back any more, so the core falls in on itself in under a second").
4. **One or two analogies of your own**, never the stock one for the topic (avoid "like a vacuum cleaner" for black holes, "like the brain" for neural networks).
5. **Mild judgment and curiosity**: "oddly rare", "the clever part is", "lots is still unknown", one real open question.
6. **Plain words over jargon.** Keep every technical term the user needs, but surround it with everyday language. Prefer short common words to long Latinate ones (use rather than utilise, show rather than demonstrate, about rather than approximately). Keep words of 10+ letters under about 7% and academic words under about 6%. Don't chase vocabulary variety; reusing simple words is fine.
7. **Keep facts, grammar and level.** No typos, slang or dumbing down. Detectors responded to voice and specifics, not sloppiness. Keep the user's dialect (Indian English, British spelling).

## Layer 3: Rhythm

- Every paragraph has at least one very short sentence (2–6 words: "Then the fuel runs out.", "It isn't.") and at least one long one (25+ words).
- Never three sentences of similar length in a row.
- Vary openings: "So", "And", "Then", "Still,", a question, a number.
- Target burstiness (the coefficient of variation of sentence length) ≥ 0.55 in the signal check.

## Layer 4: Structure and formatting

- **Break the template.** Don't use "Introduction", "Conclusion", "Types of X", "Characteristics", "Advantages/Limitations" as a full set of headings in textbook order. Write descriptive or question headings ("What a black hole actually is", "How we find something invisible"). Merge thin sections, and let section lengths differ a lot. Keep a heading the user's exam format genuinely needs, but not the whole template.
- **No Markdown symbols** (`#`, `**`, `*`) or code blocks in text meant to be pasted. Write headings as plain lines.
- **No raw LaTeX.** Write equations inline with Unicode (`z = Σ wᵢxᵢ + b`) and explain symbols in a sentence. Don't use a "Where:" list.
- **No "Term: definition" lists, no bold inline-header lists, no numbered stage lists.** Turn them into connected sentences. A plain list only if the user insists; warn it may raise the score.
- Exam-question lists become one or two sentences ("Be ready to define…, explain…, compare…").
- **Glossaries and term tables need extra care.** Turning them into back-to-back "X is Y. Z means W." sentences is not enough. In the metaheuristics test this was the only paragraph QuillBot flagged ("Technical language and jargon", "Predictable structure"). Tie each term back to the running scenario ("The fitness function is the scorecard: shorter routes score higher"), vary the sentence pattern (a colon, a question like "And convergence?", a two-sentence definition), and keep the meaning exact.
- Keep any definition the user must memorise word for word as one sentence. Detectors rarely flag a single quoted definition inside human prose.
- Sentence-case headings, straight quotes, no emoji.

## Verification loop (QuillBot in a browser)

1. Open https://quillbot.com/ai-content-detector. Focus the editor (`#aidr-input-editor`), insert the text with `document.execCommand('insertText', false, text)`, and click **Detect AI**. The page moves to a docs editor. To re-test, select all in the contenteditable editor, insert the new text, and click **Detect AI again**.
2. **Before trusting any score, confirm it is fresh:**
   - The page must not show **"No more scans left today"** or **"Outdated score"**.
   - The word count shown must match your new draft.
   - The score must have changed or re-rendered after your click. Take a screenshot to confirm.

   If the limit is reached, **stop and say so**. A stale score on screen is not a result.
3. Read the flagged sentences (yellow highlight; darker means higher probability). Click one to see QuillBot's reason. Rewrite **only the flagged parts** with more Layer 2 and Layer 3 signals, run the local signal check, then re-test. Stop after 3 rounds and report the best real score.
4. Free scans are limited (5 a day). Batch fixes before re-testing. If a CAPTCHA, sign-in wall or scan limit appears, stop and tell the user. Never get around it: no other accounts, other browsers, cleared cookies, or mirror sites used to dodge the limit.

## Final self-check
- [ ] Every original fact, number, date and formula is present and correct; every added specific is accurate.
- [ ] One through-line scenario carries most of the content.
- [ ] The narrator has a stance (first-person or formal variant, matching the register).
- [ ] No topic clichés; no textbook heading template; no Markdown, LaTeX or term-definition lists.
- [ ] Signal check: no "FIX ->" lines left, burstiness ≥ 0.55, long words ≤ 7%, academic words ≤ 6%.
- [ ] The conclusion ends on a real point or open question.
- [ ] Any score reported is a fresh, real detector score, or is clearly labelled as not checked.

## Honesty notes
- No detector is perfect, and they disagree: QuillBot, GPTZero and Turnitin use different engines. Report only scores you actually measured, and never promise a number.
- If the text is for a graded submission, mention once, without lecturing, that the user should check their course's AI-use policy.

## Appendix A: Research notes and test data

### Live QuillBot tests (model v7.1.0, Dec 2026)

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

### Published findings

- **QuillBot and Scribbr** share one engine (Scribbr wraps QuillBot's detector). QuillBot says it is a custom-trained model that also targets paraphrased AI text and AI rewrites. That is why synonym swapping fails.
- **Author-conditioned style transfer** (arXiv 2611.20158, 991 texts, QuillBot detector): rewriting in a named author's style cut the mean score from 67.9% to 11.2% and the median from 100% to 0%. Rewrites modelled on authors who write personal or conversational prose all scored 0%. Rewrites modelled on authors who mostly write expository prose about science, ideas or policy stayed detectable (about 50%+).
- **Detector features** (arXiv 2608.11256; Pangram and GPTZero): AI scores rise with the long-token ratio (10+ characters) and Academic Word List density, and fall with numeric and symbol token ratios. A humanizer that evaded detection cut the long-token ratio from 0.184 to 0.138, AWL from 0.157 to 0.121, and type-token ratio from 0.700 to 0.605. Sentence fragmenting was not the main driver.
- **Humanizer audit** (DAMAGE, arXiv 2501.03437, 19 tools): tools either swap synonyms (QuillBot), restructure sentences and paragraphs with an LLM, split sentences into single clauses, or shift register. Low-quality tools leave artifacts that are themselves detectable: fake citations, junk strings, typos, misused words, unnatural single-clause splits, and personal pronouns not in the original. The best tools make subtle, meaning-preserving changes.
- **Perplexity and burstiness**: QuillBot's own explainers say detectors weigh word predictability (perplexity) and sentence-level variation (burstiness). Low values in both suggest AI.

### Local signal checker calibration

`ai_signals.py` (Appendix B) is a hand-fit heuristic over these features. It is not a model of QuillBot. On the drafts above it ranks the 41/42/16% drafts above most 0% drafts, but it under-rates neutral-tone drafts with no Markdown. Drafts scoring under about 10 on it have scored 0–7% on QuillBot three times out of three (pre-check 4 gave 0%, pre-check 6 gave 7%). Use it to find weak paragraphs and compare drafts, never as a score to report.

## Appendix B: Local signal checker (ai_signals.py)

Pure Python 3 with no downloads. Copy it verbatim into `/tmp/ai_signals.py`. Usage: `python3 /tmp/ai_signals.py draft.txt`, or `--json` for machine-readable output.

```python
#!/usr/bin/env python3
"""Score a text for the surface signals that AI detectors (QuillBot, GPTZero,
Pangram, ...) are known to weight. Pure Python, no downloads, no network.

Usage:  python3 ai_signals.py FILE [FILE ...]
        python3 ai_signals.py --json FILE

It does NOT reproduce any detector. It reports the signals that research and
live QuillBot tests linked to higher AI scores, flags the worst paragraphs,
and gives a rough 0-100 "risk" so you can compare drafts without spending
detector scans. Always confirm with the real detector when one is available.
"""
import json
import math
import re
import statistics
import sys

# Coxhead Academic Word List: headword stems (sublists 1-5 and common others).
# Matching is by prefix, so "analy" covers analyse/analysis/analytical.
AWL_STEMS = """
analy approach area assess assum authori availab benefi concept consist constitu context contract
creat data defin deriv distribut econom environment establish estimat evident export factor
financ formul function identif incom indicat individual interpret involv issu labo legal legislat
major method occur percent period polic principl proceed process requir research respond role
section sector signific similar sourc specific structur theor vari achiev acquisit administrat
affect appropriat aspect assist categor chapter commission communit complex comput conclu conduct
consequen construct consum credit cultur design distinct element equat evaluat featur final focus
impact injur institut invest item journal maintain normal obtain participa perceiv positiv potential
previous primar purchas rang region regulat relevan resid resourc restrict secur seek select site
strateg survey text tradition transfer altern circumstan comment compensat component consent
considerab constant constrain contribut convent coordinat core corporat correspond criteri deduc
demonstrat document domina emphas ensur exclu framework fund illustrat immigra impl initial
instanc interact justif layer link locat maximi minor negat outcom partner philosoph physical
proportion publish react regist rel remov schem sequen sex shift specif sufficien task technic
technique technolog valid volum access adequa annual apparent approximat attitud attribut civil
code commit communicat concentrat confer contrast cycl debat despit dimension domestic emerg error
ethnic goal grant hence hypothes implement implicat impos integrat internal investigat job label
mechanism obvious occupat option output overall parallel paramet phas predict principal prior
professional project promot regim resolv retain series statist status stress subsequen sum summar
undertak academ adjust alter amend awar capacit challeng claus compound conflict consult contact
decline discret draft enabl energ enforc entit equivalen evolv expans expos extern facilitat
fundamental generat generation imag liberal licen logic margin medic mental modif monitor network
notion objectiv orient perspectiv precis prim psycholog pursu ratio reject reveal revolution
transform underly utili variab vision visibl widesprea dynamic fluctuat paradigm comprehensiv
facet multifacet crucial pivotal robust enhanc leverag optimi underscor highlight showcas
""".split()

AI_VOCAB = [
    "additionally", "align with", "boasts", "bolstered", "crucial", "deep dive", "delve",
    "emphasizing", "enduring", "enhance", "fostering", "foster", "garner", "highlight",
    "interplay", "intricate", "intricacies", "landscape", "meticulous", "pivotal", "robust",
    "showcase", "showcasing", "tapestry", "testament", "underscore", "valuable", "vibrant",
    "leverage", "multifaceted", "seamless", "comprehensive", "furthermore", "moreover",
    "notably", "in conclusion", "plays a crucial role", "plays a vital role", "it is important to note",
    "fascinating", "mysterious", "extensively", "various", "numerous", "overall",
]
# Stock phrases that appear in thousands of explainers; detectors find them very
# predictable. Topic-specific clichés must still be listed by hand (see SKILL.md).
STOCK_PHRASES = [
    "one of the most", "some of the most", "plays a crucial role", "plays a vital role",
    "plays an important role", "point of no return", "not even light", "in today's world",
    "ever-evolving", "at its core", "a wide range of", "it is worth noting", "in simple terms",
    "helps us understand", "help us understand", "continue to improve", "pushes the boundaries",
    "to their limit", "filling in the gaps", "the building blocks", "game changer",
    "remain unanswered", "remains unanswered", "the backbone of", "the cornerstone of",
    "is the foundation of", "a key role", "in the realm of", "when it comes to", "studied extensively",
    "beyond its event horizon", "fascinating", "mysterious objects",
]
TEMPLATE_HEADINGS = re.compile(
    r"^\s*(\d+[.)]\s*)?(introduction|conclusion|overview|summary|types of|advantages|disadvantages|"
    r"limitations|characteristics|important characteristics|applications|features|key points|"
    r"structure of|formation of|working principle|definition)\b", re.I | re.M)
FIRST_SECOND = re.compile(r"\b(i|i'm|i've|i'd|me|my|we|we're|our|us|you|you're|your)\b", re.I)
CONTRACTION = re.compile(r"\b\w+'(s|t|re|ve|d|ll|m)\b", re.I)
DEF_SENT = re.compile(r"^(the |a |an )?[\w\- ]{1,40}\b(is|are|refers to|represents|serves as)\b (a|an|the)\b", re.I)


def sentences(text):
    text = re.sub(r"\s+", " ", text)
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'(])", text)
    return [p.strip() for p in parts if len(p.split()) >= 1]


def prose_paragraphs(text):
    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    return [p for p in paras if len(p.split()) >= 12]


def analyse(text):
    raw = text
    words = re.findall(r"[A-Za-z][A-Za-z'\-]*", raw)
    lw = [w.lower() for w in words]
    n = max(len(lw), 1)
    paras = prose_paragraphs(raw)
    sents = [s for p in paras for s in sentences(p)]
    lens = [len(s.split()) for s in sents] or [0]
    mean_len = statistics.mean(lens)
    sd_len = statistics.pstdev(lens) if len(lens) > 1 else 0
    cv = sd_len / mean_len if mean_len else 0
    short = sum(1 for l in lens if l <= 6) / max(len(lens), 1)
    long_ = sum(1 for l in lens if l >= 28) / max(len(lens), 1)
    # three consecutive sentences within +-4 words of each other
    flat_runs = sum(1 for i in range(len(lens) - 2)
                    if max(lens[i:i + 3]) - min(lens[i:i + 3]) <= 4)
    flat = flat_runs / max(len(lens) - 2, 1)

    long_tok = sum(1 for w in lw if len(w) >= 10) / n
    awl = sum(1 for w in lw if any(w.startswith(s) for s in AWL_STEMS)) / n
    content = [w for w in lw if len(w) > 3]
    ttr = len(set(content[:300])) / max(len(content[:300]), 1)
    numeric = len(re.findall(r"\b\d[\d.,%]*\b", raw)) / n
    person = len(FIRST_SECOND.findall(raw)) / n
    contr = len(CONTRACTION.findall(raw)) / n
    questions = sum(1 for s in sents if s.endswith("?"))
    low = raw.lower()
    vocab_hits = {v: low.count(v) for v in AI_VOCAB if re.search(r"\b" + re.escape(v) + r"\b", low)}
    defs = sum(1 for s in sents if DEF_SENT.search(s)) / max(len(sents), 1)

    markdown = len(re.findall(r"(^#{1,6}\s)|(\*\*[^*]+\*\*)|(^\s*[-*]\s)|(\\\\?[\[\(])|(\$[^$]+\$)", raw, re.M))
    term_def_lines = len(re.findall(r"^\s*(\d+\.|[-*])?\s*\**[A-Z][\w\- ]{1,40}\**\s*[:=]\s", raw, re.M))
    emdash = raw.count("—")
    chatbot = len(re.findall(r"utm_source=|oaicite|turn0search|images\.openai\.com|I hope this helps|Let me know", raw))

    # --- rough risk model (weights hand-fit to 6 QuillBot-scored drafts; see SKILL.md) ---
    risk = 0.0
    risk += 160 * max(0, awl - 0.06)          # academic vocabulary density
    risk += 120 * max(0, long_tok - 0.07)     # long technical tokens
    risk += 55 * max(0, 0.55 - cv)            # low burstiness
    risk += 30 * max(0, 0.12 - short)         # too few very short sentences
    risk += 25 * flat                         # runs of same-length sentences
    risk += 25 * max(0, defs - 0.10)          # stacked "X is a Y" definitions
    risk += 420 * max(0, 0.012 - person)      # no human voice / reader address
    risk += 300 * max(0, 0.010 - contr)       # no contractions
    risk += 2.5 * sum(vocab_hits.values())
    risk += 1.0 * min(markdown, 20) + 2 * min(term_def_lines, 10) + 1 * emdash + 8 * chatbot
    risk -= 120 * min(numeric, 0.03)          # concrete numbers lower scores
    risk -= 2 * min(questions, 3)
    stock_hits = {s: low.count(s) for s in STOCK_PHRASES if s in low}
    template_heads = len(TEMPLATE_HEADINGS.findall(raw))
    risk += 4 * sum(stock_hits.values()) + 3 * template_heads
    risk = max(0, min(100, risk))

    # paragraph-level flags
    flagged = []
    for p in paras:
        ps = sentences(p)
        pl = [len(s.split()) for s in ps]
        pw = [w.lower() for w in re.findall(r"[A-Za-z][A-Za-z'\-]*", p)]
        pn = max(len(pw), 1)
        p_awl = sum(1 for w in pw if any(w.startswith(s) for s in AWL_STEMS)) / pn
        p_person = len(FIRST_SECOND.findall(p)) / pn
        p_contr = len(CONTRACTION.findall(p))
        p_num = len(re.findall(r"\b\d", p))
        p_cv = (statistics.pstdev(pl) / statistics.mean(pl)) if len(pl) > 1 else 0
        reasons = []
        if len(pl) >= 3 and p_cv < 0.35:
            reasons.append("even sentence lengths")
        if len(pl) >= 2 and min(pl) > 7:
            reasons.append("no short sentence")
        if p_awl > 0.10:
            reasons.append("dense academic vocabulary (%.0f%%)" % (100 * p_awl))
        if p_person == 0 and p_contr == 0:
            reasons.append("no voice (no I/we/you, no contractions)")
        if p_num == 0 and len(pw) > 40:
            reasons.append("no concrete number/example")
        if sum(1 for s in ps if DEF_SENT.search(s)) >= 2:
            reasons.append("stacked definitions")
        if len(reasons) >= 3:
            flagged.append((len(reasons), p[:90] + ("..." if len(p) > 90 else ""), reasons))
    flagged.sort(key=lambda x: -x[0])

    return {
        "words": len(lw), "sentences": len(sents), "risk_0_100": round(risk),
        "burstiness_cv": round(cv, 2), "mean_sentence_len": round(mean_len, 1),
        "short_sentence_share": round(short, 2), "long_sentence_share": round(long_, 2),
        "flat_runs_share": round(flat, 2), "long_token_ratio": round(long_tok, 3),
        "academic_word_ratio": round(awl, 3), "type_token_ratio_300": round(ttr, 2),
        "numeric_ratio": round(numeric, 3), "person_ratio": round(person, 3),
        "contraction_ratio": round(contr, 3), "questions": questions,
        "definition_sentence_share": round(defs, 2), "ai_vocab_hits": vocab_hits,
        "markdown_or_latex_marks": markdown, "term_definition_lines": term_def_lines,
        "em_dashes": emdash, "chatbot_artifacts": chatbot,
        "stock_phrases": stock_hits, "template_headings": template_heads,
        "flagged_paragraphs": [{"start": f[1], "why": f[2]} for f in flagged[:8]],
    }


TARGETS = {
    "burstiness_cv": ">= 0.55", "short_sentence_share": ">= 0.12", "long_token_ratio": "<= 0.07",
    "academic_word_ratio": "<= 0.06", "person_ratio": ">= 0.012 (voice)",
    "contraction_ratio": ">= 0.010", "definition_sentence_share": "<= 0.10",
    "markdown_or_latex_marks": "0", "term_definition_lines": "0", "chatbot_artifacts": "0",
}


def main(argv):
    as_json = "--json" in argv
    files = [a for a in argv if a != "--json"]
    if not files:
        files = ["-"]
    for f in files:
        text = sys.stdin.read() if f == "-" else open(f, encoding="utf-8").read()
        r = analyse(text)
        if as_json:
            print(json.dumps({"file": f, **r}, ensure_ascii=False, indent=1))
            continue
        print(f"== {f}: risk {r['risk_0_100']}/100  ({r['words']} words, {r['sentences']} sentences)")
        for k, t in TARGETS.items():
            print(f"   {k:28s} {str(r[k]):>8s}   target {t}")
        print(f"   {'template_headings':28s} {str(r['template_headings']):>8s}   target 0-1 (Introduction/Types of/Conclusion...)")
        if r["stock_phrases"]:
            print("   Stock phrases:", ", ".join(f"{k}x{v}" for k, v in r["stock_phrases"].items()))
        if r["ai_vocab_hits"]:
            print("   AI vocabulary:", ", ".join(f"{k}x{v}" for k, v in r["ai_vocab_hits"].items()))
        for p in r["flagged_paragraphs"]:
            print("   FIX ->", p["start"], "|", "; ".join(p["why"]))


if __name__ == "__main__":
    main(sys.argv[1:])
```
