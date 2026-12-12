"""Contextual classification of World Bank restructuring documents (revision R1, final round).

Order of evidence for each change type:
  1. Structured 'Summary of Changes' table (Changed / Not Changed columns, tick marks), 2016 onwards.
  2. Structured Yes [ X ] / No [ X ] checkbox table, 2016 to 2017 variant.
  3. Structured data-sheet fields up to 2015: 'Proposed Closing Date [if applicable]' and
     '7b. Revised Project Development Objectives/Outcomes [if applicable]'.
  4. Contextual sentence rules with negation, historical-reference and deferral filters.
The original keyword flags are kept beside the new labels for comparison.
"""
import re

TYPES = {
    "closing": [r"loan closing date", r"closing date\(s\)", r"credit closing date", r"grant closing date", r"closing date"],
    "pdo": [r"project'?s development objectives?", r"\bpdo\b", r"development objectives?"],
    "results": [r"results framework"],
    "components": [r"components and cost", r"components"],
    "reallocation": [r"reallocation"],
    "cancellation": [r"cancellations? proposed", r"cancellation"],
}
ROW_LABEL = {
    "closing": re.compile(r"(change in )?(loan |credit |grant )?closing date\(s\)", re.I),
    "pdo": re.compile(r"(change in )?project'?s development objectives?", re.I),
    "results": re.compile(r"(change in )?results framework", re.I),
    "components": re.compile(r"(change in )?components and cost", re.I),
    "reallocation": re.compile(r"reallocation between disbursement categories", re.I),
    "cancellation": re.compile(r"cancellations proposed", re.I),
}
TICK = "✔"

def _lines(txt):
    return txt.replace("\r", "").split("\n")

def tick_table(txt):
    """Return ({type: True/False}, location) from a Changed / Not Changed tick table."""
    out, loc = {}, None
    lines = _lines(txt)
    header = None
    for i, ln in enumerate(lines):
        if "Not Changed" in ln and re.search(r"\bChanged\b", ln.replace("Not Changed", "")):
            c_pos = ln.replace("Not Changed", " " * 11).find("Changed"); n_pos = ln.find("Not Changed")
            header = (c_pos, n_pos); loc = loc or "Summary of Changes table, line %d" % i
            continue
        if TICK in ln:
            for t, pat in ROW_LABEL.items():
                if pat.search(ln) and t not in out:
                    tp = ln.index(TICK)
                    if header:
                        out[t] = abs(tp - header[0]) < abs(tp - header[1])
                    else:
                        out[t] = None
    # rows without header: cluster tick positions inside the block
    if out and any(v is None for v in out.values()):
        pos = {t: next((ln.index(TICK) for ln in lines if TICK in ln and ROW_LABEL[t].search(ln)), None) for t in out}
        vals = sorted(p for p in pos.values() if p is not None)
        if vals and vals[-1] - vals[0] > 15:
            mid = (vals[0] + vals[-1]) / 2
            for t in out:
                if out[t] is None and pos[t] is not None: out[t] = pos[t] < mid
        for t in list(out):
            if out[t] is None: del out[t]
    return out, loc

YESNO = re.compile(r"Yes\s*\[\s*(X?)\s*\]\s*No\s*\[\s*(X?)\s*\]", re.I)
def checkbox_table(txt):
    out, loc = {}, None
    for i, ln in enumerate(_lines(txt)):
        m = YESNO.search(ln)
        if not m: continue
        for t, pat in ROW_LABEL.items():
            if pat.search(ln) and t not in out:
                if m.group(1).upper() == "X": out[t] = True
                elif m.group(2).upper() == "X": out[t] = False
                loc = loc or "Yes/No change table, line %d" % i
    return out, loc

DATE = r"(\d{1,2}/\d{1,2}/\d{4}|\d{1,2}-[A-Za-z]{3}-\d{4}|[A-Z][a-z]+ \d{1,2}, \d{4})"
def data_sheet(txt):
    out, loc = {}, None
    m = re.search(r"Proposed Closing Date \[if applicable\]([^\n]*)", txt)
    if m:
        out["closing"] = bool(re.search(DATE, m.group(1)))
        loc = "Data sheet: Proposed Closing Date field"
    m = re.search(r"7b\. Revised Project Development Objectives/Outcomes \[if applicable\](.{0,600})", txt, re.S)
    if m:
        body = re.split(r"\n\s*(8\.|\[\[offset|\x0c|[ivx]+\s*$)", m.group(1))[0]
        body = re.sub(r"\s+", " ", body).strip()
        out["pdo"] = len(body) > 40
        loc = (loc + "; " if loc else "") + "Data sheet: 7b Revised PDO field"
    return out, loc

NEG = re.compile(r"\b(no change|not (be )?changed?|unchanged|remain(s|ed)? (the same|unchanged|valid|relevant)|will not (be )?(change|revis|modif|extend)|no (further |proposed )?extension|without (any )?(change|extension|revision)|continues? to be relevant|no (proposed |further |other )?(changes?|revisions?|modifications?|amendments?)|(does|do|did|will|would) not (entail|involve|require|affect|include|change|alter|modify)|not (entail|involve|require|affect)\w*|nor (any )?(changes?|revisions?))\b", re.I)
HIST = re.compile(r"\b(was|were|had been|has been|have been) (previously |already |earlier )?(extended|revised|restructured|modified|changed)\b|\b(previous|prior|earlier|last|first|second|third) (restructuring|extension)\b|\bsince the (last|previous)\b|\bin (19|20)\d\d,? the (closing date|pdo)|\bunderwent (a )?restructuring\b|\bat that time\b|\bwere made\b|\b(was|were) approved on\b", re.I)
DEFER = re.compile(r"\b(future|subsequent|later|next|forthcoming) restructuring\b|\bwill be (considered|proposed) (at a later|later|in the future)", re.I)
ACT_CLOSE = re.compile(r"\b(extend(ing|ed|s)?|extension|postpon\w+)\b[^.]{0,80}\bclosing date\b|\bclosing date\b[^.]{0,80}\b(extend(ed|ing)?|extension|from\s+" + DATE + r"\s+to\s+" + DATE + r")", re.I)
ACT_PDO = re.compile(r"\b(revis(e|ing|ed)|modif(y|ying|ied)|chang(e|ing)|amend(ing|ed)?|reformulat(e|ing|ed)|refin(e|ing|ed)|clarif(y|ying|ied))\s+(the\s+|its\s+|of\s+the\s+)?(original\s+)?(pdo|project development objectives?|project'?s development objectives?)\b(?!\s+(indicator|level|target))|\b(revised|new|proposed( new| revised)?)\s+(pdo|project development objectives?)\b(?!\s+(indicator|level|target))|\b(pdo|project development objectives?)\b(?!\s+(indicator|level|target))\s+(is|are|will be|would be|to be|has been proposed to be)\s+(revis|modif|chang|reformulat|amend|refin|clarif)\w*|\bchanges? (in|to) the (pdo|project development objectives?)\b(?!\s+(indicator|level|target))", re.I)
ACT_RF = re.compile(r"\b(revis\w*|modif\w*|chang\w*|adjust\w*|updat\w*|add\w*|drop\w*|delet\w*|introduc\w*)\b[^.]{0,60}\b(results framework|indicators?|targets?)\b|\bresults framework\b[^.]{0,40}\b(is|are|will be|would be) (revis|modif|chang|updat|adjust)\w*", re.I)
ACT_COMP = re.compile(r"\b(revis\w*|modif\w*|restructur\w*|reorganiz\w*|add\w*|drop\w*|delet\w*|merg\w*|introduc\w*|new)\b[^.]{0,40}\b(components?|sub-?components?)\b", re.I)
ACT = {"closing": ACT_CLOSE, "pdo": ACT_PDO, "results": ACT_RF, "components": ACT_COMP}

def sentences(txt):
    t = re.sub(r"\s+", " ", txt)
    return re.split(r"(?<=[.;])\s+(?=[A-Z0-9(])", t)

def contextual(txt):
    """Sentence rules. Returns ({type: True/False}, {type: (evidence sentence, filter flags)})."""
    out, ev = {}, {}
    body = txt
    # skip document headings and tables of contents that only name change types
    for t, pat in ACT.items():
        hit, filt = None, []
        for s in sentences(body):
            if not pat.search(s): continue
            if ROW_LABEL.get(t) and ROW_LABEL[t].search(s) and (TICK in s or YESNO.search(s)): continue
            if len(s) < 25: continue
            flags = [n for n, r_ in (("negated", NEG), ("historical", HIST), ("deferred", DEFER)) if r_.search(s)]
            if t == "pdo" and re.search(r"\bindicators?\b", s, re.I) and not re.search(r"\b(objective statement|pdo statement|revised pdo|new pdo)\b", s, re.I):
                flags.append("indicator-only")
            if flags:
                filt.append((s[:300], flags)); continue
            hit = s[:300]; break
        out[t] = hit is not None
        ev[t] = (hit, filt[:2])
    return out, ev

def classify(txt):
    """Final labels with the source of evidence for each type."""
    labels, source, where = {}, {}, {}
    for fn, name in ((tick_table, "tick table"), (checkbox_table, "checkbox table"), (data_sheet, "data sheet")):
        o, loc = fn(txt)
        for t, v in o.items():
            if t not in labels:
                labels[t], source[t], where[t] = v, name, loc
    ctx, evid = contextual(txt)
    for t, v in ctx.items():
        if t not in labels:
            labels[t], source[t], where[t] = v, "contextual rule", "narrative sentence"
    return labels, source, where, evid
