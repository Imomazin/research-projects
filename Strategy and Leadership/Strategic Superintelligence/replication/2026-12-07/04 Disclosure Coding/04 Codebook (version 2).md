# Codebook for AI-related disclosure in annual reports (version 2, 7 December 2026)

This codebook replaces the four-category scheme used for the original exploratory coding. The original codes are preserved unchanged in `01 original excerpts and original codes.csv`.

## Unit of observation

One passage in an annual report (Form 10-K or 20-F) that contains at least one dictionary phrase: artificial intelligence, machine learning, generative AI, AI infrastructure or AI investment. The coder reads the complete sentence containing the phrase, the sentences before and after it and the section heading. Where these cannot be read, the passage is coded *Ambiguous or insufficient context*.

## Categories

| Code | Category | Definition | Decision test |
|---|---|---|---|
| PRD | AI product or service | AI sold or offered to external customers | Is the AI something customers buy, use or access? |
| INT | Internal operational adoption | AI used within the reporting organisation | Does the firm itself use AI in its operations or decisions? |
| ANN | Announced investment | A proposed, planned or forward-looking resource commitment | Is spending described as intended or expected, without approval or execution? |
| AUT | Authorised commitment | Explicitly approved, budgeted or contracted expenditure | Is there evidence of approval, a budget or a binding contract, without evidence of spending? |
| IMP | Implemented investment | Documented actual spending or deployment | Is spending, acquisition or assets in service reported as having occurred? |
| GOV | Governance and organisational change | Changes to decision rights, roles, governance or operating structures | Does the passage report a change in who decides, how, or in organisational structure? |
| RSK | Risk disclosure | AI-related uncertainty, threats, costs or regulatory concerns | Is AI presented as a source of risk, cost or uncertainty? |
| ASP | Strategic aspiration | General statements about expected opportunities | Is the statement about intent or opportunity without a specific commitment? |
| CTX | Contextual mention | Definitions, market commentary or incidental references | Is AI mentioned only to define a term or describe the market? |
| AMB | Ambiguous or insufficient context | Evidence does not support a defensible classification | Would two careful readers be unable to agree from the text available? |

## Primary-label hierarchy and multiple labels

A passage receives one primary label and, where it genuinely contains a second distinct category, one secondary label. When several categories apply, the primary label follows this order, which gives priority to the most consequential and most verifiable statement:

IMP > AUT > ANN > GOV > INT > PRD > RSK > ASP > CTX

Two rules override the hierarchy. A passage located in a risk-factor section or in the cautionary statement on forward-looking statements is coded RSK or ANN respectively unless it reports completed spending. An AI product offered to customers is never coded INT, and a statement that a firm sells AI is never evidence of internal adoption for strategic decision-making.

## Distinguishing intention, authorisation, implementation and outcome

* Intention (ANN, ASP): words such as *plan*, *expect*, *intend*, *will*, *increasing investments* without amounts approved or spent.
* Authorisation (AUT): approved budgets, contractual purchase commitments, board approval.
* Implementation (IMP): amounts spent, assets placed in service, acquisitions completed, systems deployed.
* Outcome: results of an investment are not coded here; they are not evidence of commitment.

## Exclusion rules

Exclude from analysis: passages where the dictionary phrase is part of a company or product name unrelated to AI; exhibit indexes; duplicated passages within the same report (code the first occurrence only); and passages that repeat the same firm's previous-year text verbatim, which are flagged and reported separately as boilerplate.

## Examples drawn from recovered filing text

Fragments below were retrieved from the SEC filings named; the retrieval tool limited quotation to about 125 characters, so coders must read the full passage in the source.

* **Positive example, IMP (secondary ANN).** Accenture, FY2025 10-K, Item 1 Business: "our early and decisive decision in fiscal 2023 to invest significantly to become a leader in generative AI". The decision was taken in a past year and the investment is described as having positioned the firm, so implementation is reported; the multi-year amount implies continuing spending.
* **Positive example, IMP.** Tesla, FY2024 10-K, Note 2, table of useful lives: "AI infrastructure | 5 to 30 years". Owned data centres are assets in service.
* **Counterexample to commitment, RSK.** Microsoft, FY2026 10-K, MD&A, Economic Conditions, Challenges, and Risks: "The investments we are making in cloud and AI infrastructure and devices will continue to increase our operating costs". The passage discusses the cost consequences of investment as a risk; it is not itself a record of authorised or implemented spending.
* **Counterexample to commitment, ANN.** Walmart, FY2025 and FY2026 10-K, Cautionary Statement on forward-looking statements: "our increasing investments in eCommerce, technology (including the use of artificial intelligence "AI" ...)". A forward-looking topic list, not evidence that spending occurred.
* **Counterexample to commitment, RSK.** Walmart, FY2024 10-K, Item 1A Risk Factors: "Our strategy, which includes investments in eCommerce, technology, including the use of artificial intelligence technology,".
* **Ambiguous example (ASP or INT, secondary PRD).** Meta, FY2024 and FY2025 10-K, Item 1 Business: "Our AI investments support initiatives across our products and services, helping power the systems that rank content". The passage describes where AI investment is directed, mixes internal use (ranking) with customer-facing tools and gives no amount.
* **Ambiguous example (CTX: financing).** Intel, FY2025 10-K, MD&A, Private Placement Share Sale Agreements: equity sales that the filing links to funding strategic investments including AI infrastructure. The passage records financing, not an AI investment.
* **Ambiguous example (PRD, secondary IMP).** Microsoft, FY2024 10-K, Item 1 Business: the cloud business is served "by our network of cloud computing and AI infrastructure and datacenters". Describes an offering and existing assets without a specific commitment.

## Adjudication

Where two independent coders disagree, each code is preserved. A third reader adjudicates using the decision tests above, records the adjudicated code in a separate column and states the reason. Agreement statistics are computed on the independent codes, never on adjudicated codes.

## Status

No human coding has been carried out at the date of this package. The original codes were assigned by a generative AI system; the keyword rule was written after the excerpts had been read and contains terms specific to particular excerpts, so its agreement with the AI codes is not an independent check.
