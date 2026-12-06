# Incremental evidence, 6 December 2026

Previous corpus: main at 29c2217e9a0c88bf1c642c32db3ec75f4510ab9d. This directory adds new evidence. It is not a replacement for earlier datasets.

| Data | Rows | Unit, interpretation |
|---|---:|---|
| SEC XBRL financial facts (25 ticker CSVs) | 7,834 | Reported facts, including restatements and comparative years; not unique observations |
| SEC annual filing index | 136 | Annual filing links from SEC submissions metadata, 2019 onward |
| SEC fiscal-period panel | 1,665 | Derived distinct ticker/end-date/metric/currency observations, across 234 ticker/end-date groups; subset of the above facts |
| SEC annual report text metrics | 111 | Actual 10-K/20-F HTML downloads successfully parsed; 107 short phrase locators, 25 firms, fiscal period ends 2021 onward |
| Annual report PDF evidence | 623 | Nonempty pages, five annual reports (Microsoft 2023/24, Amazon 2023/24, Intel 2024); overlapping documents with SEC reports; not distinct company-year observations |
| AI investment series | 1,011 | Raw rows from three OWID CSVs; country/region/world/time and investment categories, consult metadata |
| Corporate investment announcement register | 20 | Selected company statements; mixed units, statuses and scopes; not a representative sample |
| Crossref additions | 16,576 | Unique DOIs excluding 2,847 prior DOI strings; 19 successful query pulls, one HTTP 429; unscreened candidate works |

## Using the data

* Read all partitioned CSVs in academic/ (crossref-new-*.csv); do not sum the query counts as unique publications. The consolidated old+new set contains 19,423 unique DOI strings plus 140 earlier OpenAlex entries without DOI; non-DOI duplicates and relevance remain to be checked. Crossref metadata are not full texts and retrieval is not proof of conceptual originality.
* Use the SEC financial-facts files for traceability and the derived fiscal-period panel for starting analysis. The panel selects duration 330–400 days for annual flow metrics, latest filing for each ticker/period/metric/currency with revenue tag priority. Stock measures need no duration. Verify tag meaning, align fiscal year-ends, check amendments and restatements; do not use future restatements for predictive designs. R&D and total capital expenditure do not measure AI expenditure.
* Annual-report text metrics come from downloaded original SEC HTML, not search snippets. The file includes accession, source URL, SHA-256, word count and defined keyword counts. They measure disclosure language intensity, not implementation, organizational intelligence, governance quality, decision-making performance or realized investment. Use per-10,000-word normalization and sensitivity tests; manually check narrative context and boilerplate. PDF evidence is an overlapping alternative source.
* Investment series are external aggregate data via OWID, with original provider provenance and definitions in the metadata files. The investment announcement table separates completed equity investment, announcements, total capex and guidance. Never sum overlapping announcements or mixed currencies. No firm-wide AI spending panel exists in these data. An announcement is not proof that cash was spent.
* The public folder contains factual metadata, computed counts, evidence locators and sources. The original large SEC HTML files and third-party PDFs were downloaded for extraction, but are not republished in this public repository. Original URLs, hashes and the extraction method are available for verification.
* Research design: combine firm-level financial outcomes, report disclosure intensity and selected documented investment events, supported by prior JRC, Epoch and WDI datasets. Avoid conflating levels of analysis. Report uncertainty, selected sample, missingness, noncausal associations, and untested constructs explicitly.

## Journal-specific corpus

All 547 Crossref records returned for Strategic Change (ISSN 1099-1697) from 2020 onwards are partitioned in academic/strategic-change-journal-*.csv. 521 are additional unique DOIs after comparison with the prior and expanded corpora. Total distinct DOI strings across all three are 19944. Screen document type and substantive relevance.
