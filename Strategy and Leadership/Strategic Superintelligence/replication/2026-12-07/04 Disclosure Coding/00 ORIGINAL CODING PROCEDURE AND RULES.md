# Original exploratory coding procedure

The original codes were assigned by a generative AI system (Claude, Anthropic) during an analysis session, by reading each archived locator against the four category definitions recorded as comments in `ssi-final-analysis.py`. No separate prompt log was kept; the definitions below are the only written instructions. The codes were then entered in the script. The keyword rule was written afterwards, with knowledge of the excerpts, and includes excerpt-specific terms; its agreement with the AI codes is not an independent check. No human has coded the excerpts.

```python
# Primary coding, assigned by reading each excerpt (one excerpt per report): P product or
# offering; R risk or uncertainty; C resource commitment (spend, investment, assets);
# X market context, definition or glossary. Commitments are split into planned (Cp) and
# implemented or existing (Ci). INT flags explicit internal use of AI by the firm.
CODES = ("Cp Cp Ci Cp X X P P P R "      # 0-9
         "R R P P Ci Ci P R P P "        # 10-19
         "P P Cp P X X X P R R "         # 20-29
         "P P R R R R P P P P "          # 30-39
         "P P X R P P P P P P "          # 40-49
         "P X P R P X Ci P P R "         # 50-59
         "R P P P P R Cp Cp Cp P "       # 60-69
         "Cp X X P P R R R R R "         # 70-79
         "R X P P P P P R R R "          # 80-89
         "P P X P P R R R R R "          # 90-99
         "R R P P X P P").split()       # 100-106
assert len(CODES) == len(loc), (len(CODES), len(loc))
INTERNAL = {66, 67, 68, 95, 96, 97, 98, 99}
loc["code_manual"] = CODES
loc["internal_use_flag"] = loc.index.isin(INTERNAL)
loc["fy"] = fiscal_year(loc["report_date"])


def rule_code(s: str) -> str:
    s = s.lower()
    if any(k in s for k in ("invest", "capital", "years leasehold", " to 30 years", "new stores")):
        return "C"
    if any(k in s for k in ("risk", "may ", "could", "threat", "challenge", "regulat", "obligation", "reluctance",
                            "constraints", "infringement", "losing", "safety")):
        return "R"
    if any(k in s for k in ("offer", "platform", "product", "solution", "designed", "enable", "deliver",
                            "workload", "customers access", "expertise", "provide", "technolog")):
        return "P"
    return "X"


```
