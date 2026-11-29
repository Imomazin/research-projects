"""Transparent rule-based extraction of supervision ratings, dates and restructuring
content from public ISR and Project Paper text. Every rule is a visible regular
expression; nothing is inferred by a statistical model."""
import re

SCALE6 = {"highly satisfactory": 6, "satisfactory": 5, "moderately satisfactory": 4,
          "moderately unsatisfactory": 3, "unsatisfactory": 2, "highly unsatisfactory": 1}
RISK4 = {"low": 1, "moderate": 2, "substantial": 3, "high": 4}
R6 = r"(Highly\s+Satisfactory|Moderately\s+Satisfactory|Moderately\s+Unsatisfactory|Highly\s+Unsatisfactory|Satisfactory|Unsatisfactory|Not\s+Rated|--)"
R4 = r"(Low|Moderate|Substantial|High|Not\s+Rated|--)"
MONTHS = {m: i for i, m in enumerate(["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}

def _norm(x):
    return re.sub(r"\s+", " ", x).strip().lower() if x else None

def _ratings_after(text, label, vocab, span=260):
    """Return the ordered rating tokens that follow a label on the same logical row."""
    m = re.search(label, text, re.I)
    if not m:
        return None, None, None
    seg = text[m.end(): m.end() + span]
    seg = re.split(r"\n\s*\n|\n\s*(?:Overall|Progress|4\.|KEY|Key|Implementation Status)", seg, maxsplit=1)[0]
    toks = [_norm(t) for t in re.findall(vocab, seg)]
    toks = [t for t in toks if t]
    return toks, m.start(), seg

def parse_date(s):
    if not s: return None
    s = s.strip()
    m = re.match(r"(\d{1,2})[- ]([A-Za-z]{3})[A-Za-z]*[- ,]+(\d{4})", s)
    if m and m.group(2).lower() in MONTHS:
        return f"{int(m.group(3)):04d}-{MONTHS[m.group(2).lower()]:02d}-{int(m.group(1)):02d}"
    m = re.match(r"([A-Za-z]{3})[A-Za-z]*\.?\s+(\d{1,2}),?\s+(\d{4})", s)
    if m and m.group(1).lower() in MONTHS:
        return f"{int(m.group(3)):04d}-{MONTHS[m.group(1).lower()]:02d}-{int(m.group(2)):02d}"
    m = re.match(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        return f"{int(m.group(3)):04d}-{int(m.group(1)):02d}-{int(m.group(2)):02d}"
    return None

def isr(text):
    """Extract current and previous PDO, IP and overall risk ratings and key dates."""
    out = {}
    for key, label, vocab, scale in [
        ("pdo", r"Progress\s+towards\s+achievement\s+of\s+(?:the\s+)?PDO", R6, SCALE6),
        ("ip", r"Overall\s+Implementation\s+Progress\s*\(IP\)", R6, SCALE6),
        ("risk", r"Overall\s+Risk\s+Rating", R4, RISK4)]:
        toks, pos, seg = _ratings_after(text, label, vocab)
        if toks is None:
            out[f"{key}_found"] = False; continue
        out[f"{key}_found"] = True
        if len(toks) >= 2:
            prev, cur = toks[0], toks[1]
        elif len(toks) == 1:
            prev, cur = None, toks[0]
        else:
            prev, cur = None, None
        out[f"{key}_prev"] = scale.get(prev) if prev else None
        out[f"{key}_cur"] = scale.get(cur) if cur else None
        out[f"{key}_tokens"] = "|".join(toks)
    m = re.search(r"Archived\s+on\s+(\d{1,2}-[A-Za-z]{3}-\d{4})", text)
    out["archived_date"] = parse_date(m.group(1)) if m else None
    m = re.search(r"Seq\.?\s*No\.?\s*:?\s*(\d+)", text, re.I) or re.search(r"Sequence\s+(?:No\s*:?\s*)?(\d+)", text, re.I)
    out["seq_no"] = int(m.group(1)) if m else None
    for key, pat in [("original_closing", r"Original\s+Closing\s+Date"), ("revised_closing", r"Revised\s+Closing\s+Date"),
                     ("effectiveness", r"Effectiveness\s+Date"), ("approval", r"(?:Board\s+)?Approval\s+Date"),
                     ("mtr", r"(?:Planned|Actual)?\s*Mid[- ]?Term\s+Review\s+Date")]:
        m = re.search(pat + r"[\s:]*([0-9]{1,2}[- ][A-Za-z]{3}[A-Za-z]*[- ,]+[0-9]{4}|[A-Za-z]{3}[A-Za-z]*\.? [0-9]{1,2},? [0-9]{4}|[0-9]{1,2}/[0-9]{1,2}/[0-9]{4})", text, re.I)
        out[key + "_date"] = parse_date(m.group(1)) if m else None
    out["n_pdo_indicators"] = len(re.findall(r"Comments on\s+achieving targets|Comments\s*:\s*\n", text[:40000])) or None
    out["problem_flag"] = bool(re.search(r"\b(?:Actual|Potential)\s+Problem\s+Project\b", text, re.I))
    return out

def restructuring(title, text):
    """Classify a Project Paper and the changes it records."""
    t = (title or "") + "\n" + (text or "")
    low = t.lower()
    kind = ("restructuring" if re.search(r"restructuring", (title or ""), re.I) else
            "additional financing" if re.search(r"additional\s+financ|financement\s+addition|financiamiento\s+adicional", t[:3000], re.I) else
            "restructuring" if re.search(r"restructuring\s+paper|proposed\s+(?:project\s+)?restructuring", t[:4000], re.I) else "other")
    return {"pp_kind": kind,
            "level": (re.search(r"Level\s*(1|2|I{1,2})\b", t) or [None, None])[1],
            "chg_closing_date": bool(re.search(r"(extension|extend)\w*\s+(?:of\s+)?(?:the\s+)?closing\s+date|change\s+in\s+(?:loan\s+)?closing\s+date", low)),
            "chg_pdo": bool(re.search(r"change\s+in\s+(?:the\s+)?(?:project\s+)?development\s+objective|revis\w+\s+(?:the\s+)?pdo|change\s+in\s+pdo", low)),
            "chg_results": bool(re.search(r"change\s+in\s+results\s+framework|revis\w+\s+(?:the\s+)?results\s+framework", low)),
            "chg_reallocation": bool(re.search(r"realloca", low)),
            "chg_cancellation": bool(re.search(r"cancell?ation|partial\s+cancel", low)),
            "chg_components": bool(re.search(r"change\s+in\s+components|revis\w+\s+(?:the\s+)?components", low))}
