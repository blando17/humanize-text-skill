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
