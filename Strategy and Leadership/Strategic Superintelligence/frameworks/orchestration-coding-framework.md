# Dataset G: strategic orchestration coding framework

Version 1.0, 6 December 2026. Unit of analysis: organisation-year, coded from public documents only (annual reports, 10-K Items 1, 1A and 7, proxy statements, governance reports, investor presentations, earnings call transcripts where licensed).

## Coding rules

1. Code only what a document states or shows. Inference from outcomes is not allowed.
2. Each code takes one of four values:
   - **2 Evidenced**: a specific mechanism is described (who, what, when).
   - **1 Asserted**: the organisation claims the practice without describing a mechanism.
   - **0 Not disclosed**: no relevant statement found in the documents reviewed.
   - **-1 Contrary evidence**: the documents describe a practice that contradicts the dimension.
3. `0` means absence of disclosure. It is never evidence that a capability is missing.
4. Every non-zero code carries a verbatim excerpt of no more than 40 words, the document, page or section and the URL.
5. Two coders code independently. Report Krippendorff's alpha per dimension before reconciliation. Dimensions with alpha below 0.67 are reported as exploratory.
6. Codes are not summed into an index. No SSI score is produced from this framework.

## Dimensions

| Code | Dimension | Evidenced (2) looks like | Not sufficient |
|---|---|---|---|
| G1 | Intelligence diversity | Named use of heterogeneous sources: proprietary data, frontline input, external experts, more than one model family | "We use AI and analytics" |
| G2 | Independent strategic challenge | A named body or role challenges proposals before approval (red team, investment committee with dissent duty) | Generic board oversight language |
| G3 | Competing interpretations | Documents show alternative scenarios or options considered and why they were not chosen | Single-scenario plans |
| G4 | Decision rights | Named owner for strategic decisions involving AI recommendations | "Management is responsible" |
| G5 | Executive accountability | Remuneration or performance review linked to decision outcomes, not activity | Activity metrics only |
| G6 | Selective commitment | Explicit statements of what the firm will not do; exits; declined opportunities | Lists of priorities without trade-offs |
| G7 | Resource reallocation | Quantified reallocation of capital or people between units across years | Stable allocation descriptions |
| G8 | Strategic experimentation | Time-limited pilots with stated success criteria and outcomes | "We experiment" |
| G9 | Learning mechanisms | Post-decision reviews whose findings are reported | Lessons-learned rhetoric |
| G10 | Reversibility | Pre-set stop or reversal criteria for major initiatives | None |
| G11 | Escalation mechanisms | Defined route for staff or systems to escalate a disputed recommendation | Whistle-blowing policy alone |
| G12 | Organisational adaptation | Structural change explicitly tied to new evidence | Restructuring with no stated rationale |

## Output schema

`datasets/processed/orchestration-codes.csv`: organisation, year, document, dimension, code, excerpt, location, url, coder, coded_on.

## Relation to the frameworks

G1 maps to intelligence acquisition, G2 and G3 to contestation, G4, G5 and G11 to discrimination, G6 and G7 to selective commitment, G8, G9, G10 and G12 to recursive adaptation.
