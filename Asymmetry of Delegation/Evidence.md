# Decision authority in internet services

Public research materials | 28 December 2026 | Release A

This standalone evidence file combines the public study design, data tables and source registers. All record numbers refer to the source files specified below. Original field reports are administrative descriptions. The decision rules are researcher interpretations. Independent coding is outstanding. No interview records, private manuscripts or participant data form part of this release.

## How to read the evidence

A system may continue operating while a person gains approval rights. A system can also disappear while the same function continues elsewhere. Distinguish permission to execute, permission to decide what reaches a reviewer and authority to reverse an outcome. None of the inventory fields directly measures distrust. The code below tests reporting coverage only.

## Full inventory cross-check

The table gives raw counts before suppression. 'Missing class' is a blank source entry in column L. Stage comes from column H. An explicit public release means column G equals a) No in response to withholding. This subset excludes unknown disclosure flags. Compare rows within each screen only.

Screen | Stage | Rows | Classification present | Missing class | Missing per cent
---|---|---:|---:|---:|---:
Full | Pre-deployment | 1479 | 1467 | 12 | 0.81
Full | Pilot | 440 | 435 | 5 | 1.14
Full | Deployed | 1040 | 1037 | 3 | 0.29
Full | Retired | 314 | 10 | 304 | 96.82
Full | Unreported | 338 | 0 | 338 | 100.00
Explicit public release | Pre-deployment | 1129 | 1129 | 0 | 0.00
Explicit public release | Pilot | 346 | 346 | 0 | 0.00
Explicit public release | Deployed | 729 | 729 | 0 | 0.00
Explicit public release | Retired | 189 | 10 | 179 | 94.71
Explicit public release | Unreported | 59 | 0 | 59 | 100.00

The comparison concerns missing labels across all AI. Retired rows may have fewer required fields by design. Treat administrative selection as a rival explanation. A restriction to labelled rows can remove the outcomes of interest. It cannot establish which technologies were actually retired, why they were retired or who acquired a veto.

Reproduce with pandas after loading the pinned 2025 individual inventory as Inventory.xlsx.

```python
import pandas as pd
d = pd.read_excel("Inventory.xlsx", header=1)
d.columns = range(36)
for x in (d, d[d[6] == "a) No"]):
    print(pd.crosstab(x[7].str[0].fillna("?"), x[11].isna()))
```

## Within-agency check

US Department of Homeland Security. Earlier records 82, 83 and 84 concern commercial generation of text, images and code. In the later individual inventory, rows 2013 to 2015 are retired. Below are the related later commercial workbook records. They establish related agency activity. No person, system or authorisation is matched across the two reporting schedules. The Office of Management and Budget introduced consolidated reporting for common commercial tasks. Treat a classification change as a serious alternative explanation.

* Commercial sheet row 126 | Department of Homeland Security | Editing images, videos, or other public affairs materials using AI. | Yes
* Commercial sheet row 128 | Department of Homeland Security | Generating first drafts of documents, briefing, or communication materials using AI. | Yes
* Commercial sheet row 133 | Department of Homeland Security | Generating code using AI. | Yes

## Prior research and interpretation

Test the explanation against automation and augmentation (https://doi.org/10.5465/amr.2018.0072), delegation to agentic artefacts (https://aisel.aisnet.org/misq/vol45/iss1/12/), algorithm aversion (https://pubmed.ncbi.nlm.nih.gov/25401381/) and experimental trust adjustment (https://pmc.ncbi.nlm.nih.gov/articles/PMC10374998/). R17 in the source register reports more automatic approvals and more interruptions among experienced users. Cross-sectional usage differences cannot establish what an individual did after losing trust.


## Inventory sources

 ```csv
Local name,Pinned source,Git blob
Earlier.csv,https://github.com/ombegov/2024-Federal-AI-Use-Case-Inventory/blob/4a29d132291261d4829b187acd8af618e7295294/data/2024_consolidated_ai_inventory_raw.csv,745532f678d32d09de6257c20a8f2ca98473a61f
Inventory.xlsx,https://github.com/ombegov/2025-Federal-Agency-AI-Use-Case-Inventory/blob/06c7ebeef5b376524211042bd9673b2a7fefd3e3/Data/2025_individually_reported_AI_use_cases.xlsx,7858d38f823c8dc60ff452c8af70857c301088f4
Products.xlsx,https://github.com/ombegov/2025-Federal-Agency-AI-Use-Case-Inventory/blob/06c7ebeef5b376524211042bd9673b2a7fefd3e3/Data/2025_consolidated_COTS_AI_use_cases.xlsx,b68b1901a4214272cf9edff3cf0f678493991462
 ```

## Sensitivity

 ```csv
Screen,N,Deployed,Retired,Retired without class,Stage missing,Pilot or earlier
Full,352,250,58,57,30,14
Unrestricted,352,250,58,57,30,14
Explicit release,167,125,10,9,25,7
Exact name,322,228,52,51,28,14
Class known,262,249,1,0,0,12
Earlier marker,24,18,5,5,0,1
Later GenAI,27,27,0,0,0,0
Omit CFTC,351,249,58,57,30,14
Omit DHS,306,216,47,46,30,13
Omit DOC,347,250,58,57,25,14
Omit DOE,331,230,57,56,30,14
Omit DOL,336,236,58,57,30,12
Omit EPA,351,249,58,57,30,14
Omit FDIC,346,244,58,57,30,14
Omit FRB,338,236,58,57,30,14
Omit FTC,347,246,57,57,30,14
Omit HHS,307,213,55,54,30,9
Omit HUD,348,247,57,56,30,14
Omit NSF,350,250,58,57,30,12
Omit SEC,346,245,57,56,30,14
Omit SSA,337,235,58,57,30,14
Omit STATE,350,249,57,56,30,14
Omit TREAS,345,245,56,55,30,14
Omit TVA,327,250,58,57,5,14
Omit USDA,317,225,49,48,30,13
Omit VA,256,185,30,29,30,11
 ```

## Safeguards

 ```csv
Screen,N,Field,Response,Count
All reported GenAI,15,Fail safe,c) In-progress,10
All reported GenAI,15,Fail safe,a) Yes,4
All reported GenAI,15,Fail safe,Unreported,1
All reported GenAI,15,Appeal,c) Establishment of an appropriate appeal process is in-progress,10
All reported GenAI,15,Appeal,b) Not applicable,4
All reported GenAI,15,Appeal,Unreported,1
Without DOJ,6,Fail safe,a) Yes,4
Without DOJ,6,Fail safe,c) In-progress,1
Without DOJ,6,Fail safe,Unreported,1
Without DOJ,6,Appeal,b) Not applicable,4
Without DOJ,6,Appeal,c) Establishment of an appropriate appeal process is in-progress,1
Without DOJ,6,Appeal,Unreported,1
Explicit release,13,Fail safe,c) In-progress,9
Explicit release,13,Fail safe,a) Yes,4
Explicit release,13,Appeal,c) Establishment of an appropriate appeal process is in-progress,9
Explicit release,13,Appeal,b) Not applicable,4
 ```

## Decision rules

 ```csv
Source,Institution,Year or status,Task,Control,Reading
OMB 568,FRB,Pilot,Camera transcripts,Approval,"A designated member reviews, edits and approves the transcript."
OMB 618,HHS,Deployed,Grant compliance,Advice,Staff receive initial assessments and passages for review. Binding disposition is unknown.
OMB 843,HHS,Pilot,Style editing,Review,The agency describes human review as essential for important documents.
OMB 852,HHS,Pilot,Regulatory summaries,Review,Reviewers verify and refine preliminary text.
OMB 978,HHS,Deployed,Nomination slates,Advice,The bot answers quality questions to inform slate approval.
OMB 1283,DOL,Deployed,Benefit forms,Exception,AI processes routine forms. People review changes in circumstances. The record does not delegate eligibility.
OMB 1504,DOJ,Deployed,Redaction,Approval,Staff review and approve redactions before use.
OMB 1537,DOJ,Pilot,Anomaly triage,Advice,Analysts receive results for review. No autonomous sanction is documented.
OMB 1778,DOJ,Deployed,Procurement,Approval,A warranted contracting officer retains final authority over the decision.
OMB 3211,State Department,Deployed,Translation,Review,Professional translators post-edit the draft.
OMB 3255,State Department,Deployed,Support,Execution,The bot answers lower tier requests without routine human intervention.
OMB 3264,State Department,Deployed,Research translation,Review,The translation carries an unofficial designation and requires human review.
OMB 3337,DOE,Deployed,Form completion,Approval,The system completes forms for human validation and approval.
R1,GitHub,2025,Code review,Approval,The person initiating the work cannot satisfy a required review on the resulting pull request.
R2,Anthropic,2026,Claude Code auto mode,Machine review,In the optional mode a classifier handles permission decisions previously presented to the user.
R3,OpenAI,2026,Codex auto review,Machine review,A separate agent screens proposed actions. Some still require a human decision.
R4,Microsoft,Accessed 2026,Autopilot content changes,Machine review,The automatic reviewer evaluates changes to mail and calendar content.
R4,Microsoft,Accessed 2026,Autopilot payments,Approval,Sensitive payment actions require personal approval even when previously requested.
R5,Google,2026,Chrome purchases,Approval,The browser pauses for confirmation or completion by the user.
R5,Google,2026,Chrome social posts,Approval,The post can require confirmation or direct completion by the user.
R6,Visa and partners,Pilot,Invoice payment,Execution,An agent executes already approved invoice payments. No authority to approve the debt is established.
R7,PayPal and Meta,2026,Muse purchase,Approval,The shopper must confirm before a transaction-specific virtual card funds the order.
R8,OpenAI,2025,Instant Checkout,Approval,The user confirms the order and payment details.
R9,OpenAI,2026,Wallet,Approval,Each purchase requires approval. Standing mandates are described as a future possibility.
R10,Google,2025,Agentic checkout,Approval,Price tracking can trigger a prompt. A user confirms the order and shipping details.
R11,Amazon,2025,Buy for Me,Approval,A customer confirms checkout data before the agent purchases from an external store.
R12,NSW Land and Environment Court,2025,Citations,Review,The author verifies authorities in submissions under the practice note.
R13,Federal Court of Australia,2026,Disclosure,Disclosure,The court can require the filer to explain whether and how generative AI was used.
R14,UK tribunal guidance,2026,Submissions,Review,The sender retains responsibility and checks facts and authorities against original sources.
R15,US District of Colorado NYW,2026,Filing certification,Review,The filer certifies human review of AI wording even following edits.
R16,Singapore courts,2024,Document preparation,Conditional use,The guide permits AI preparation subject to compliance. Actual usage is unknown.
 ```

## Documentary sources

 ```csv
Source,Document,URL
R1,GitHub Copilot: Meet the new coding agent - The GitHub Blog,https://github.blog/news-insights/product-news/github-copilot-meet-the-new-coding-agent/
R2,How we built Claude Code auto mode \ Anthropic,https://www.anthropic.com/research/claude-code-auto-mode
R3,Auto-review of agent actions without synchronous human oversight | OpenAI,https://openai.com/safety-alignment/auto-review/
R4,How Autopilot reviews actions | Microsoft Learn,https://learn.microsoft.com/en-us/copilot/autopilot/approval
R5,"Chrome gets new Gemini 3 features, including auto browse",https://blog.google/products-and-platforms/products/chrome/gemini-3-auto-browse/
R6,"Visa, BILL, and Billtrust launch pilot for AI payments | Visa",https://corporate.visa.com/content/VISA/visacorporate/global/en/home/sites/visa-perspectives/newsroom/visa-bill-billtrust-launch-pilot.html
R7,PayPal Is Now Available Within Muse From Meta | PayPal UK,https://api-c.paypal.com/uk/brc/article/paypal-in-meta-muse
R8,Buy it in ChatGPT: Instant Checkout and the Agentic Commerce Protocol | OpenAI,https://openai.com/index/buy-it-in-chatgpt/
R9,Introducing ChatGPT Wallet | OpenAI,https://openai.com/index/introducing-chatgpt-wallet/
R10,Google Shopping launches agentic checkout and more AI shopping tools,https://blog.google/products-and-platforms/products/shopping/agentic-checkout-holiday-ai-shopping/
R11,Buy for Me button on Amazon Shopping app: Purchase items Amazon doesn’t sell,https://www.aboutamazon.com/news/retail/amazon-shopping-app-buy-for-me-brands
R12,Practice Note - Use of Generative Artificial Intelligence UPDATED 12 February 2025,https://lec.nsw.gov.au/documents/practice-notes/Practice_Note_-_Use_of_Generative_Artificial_Intelligence_UPDATED.pdf#page=4
R13,Use of Generative Artificial Intelligence Practice Note (GPN-AI),https://www.fedcourt.gov.au/law-and-practice/practice-documents/practice-notes/gpn-ai
R14,Presidential Guidance - The Use of Artificial Intelligence,https://www.judiciary.uk/wp-content/uploads/2026/12/Presidential-Guidance-The-Use-of-Artificial-Intelligence.pdf#page=4
R15,USE OF GENERATIVE ARTIFICIAL INTELLIGENCE (“AI”) IN COURT FILINGS,https://www.cod.uscourts.gov/Portals/0/Documents/Judges/NYW/NYW_Standing_Order_Regarding_AI_Certification.pdf
R16,GUIDE ON THE USE OF GENERATIVE ARTIFICIAL INTELLIGENCE TOOLS BY COURT USERS,https://www.judiciary.gov.sg/docs/default-source/circulars/2024/registrar%27s_circular_no_1_2024_supreme_court.pdf
R17,Measuring AI agent autonomy in practice \ Anthropic,https://www.anthropic.com/research/measuring-agent-autonomy
 ```

## Baseline audit

 ```csv
row,prior,Agency,Baseline,Earlier marker,Stage,Class,Explicit release,Exact name,Reading,Earlier title
605,621,HHS,Operation and Maintenance,True,c,Generative AI,True,True,Candidate generative application,Ask HR Policy
607,623,HHS,Operation and Maintenance,True,c,Generative AI,True,True,Candidate generative application,Collective Bargaining Compass
608,624,HHS,Operation and Maintenance,True,c,Generative AI,True,True,Candidate generative application,Discover User Assistant
609,625,HHS,Operation and Maintenance,True,d,Unknown,True,True,Candidate generative application,Policy Knowledge Base Data Migration
679,690,HHS,Operation and Maintenance,True,c,Natural Language Processing,True,True,Classification only,Semi-Automated Nonresponse Detection for Surveys (SANDS)
928,845,HHS,Operation and Maintenance,True,c,Generative AI,True,True,Candidate generative application,NHLBI Chat
1966,92,DHS,Operation and Maintenance,True,c,Generative AI,False,True,Candidate generative application,OCFO Response Augmentation Suite
1979,128,DHS,Operation and Maintenance,True,c,Generative AI,False,True,Candidate generative application,DHS-Chat
2013,82,DHS,Operation and Maintenance,True,d,Unknown,False,True,Candidate generative application,Commercial Generative AI for Text Generation (AI Chatbot)
2014,83,DHS,Operation and Maintenance,True,d,Unknown,False,True,Candidate generative application,Commercial Generative AI for Image Generation
2015,84,DHS,Operation and Maintenance,True,d,Unknown,False,True,Candidate generative application,Commercial Generative AI for Code Generation
2182,1613,VA,Operation and Maintenance,True,a,Natural Language Processing,False,True,Future revision,Clinician-Administered PTSD Scale for DSM-5 (CAPS-5) Clinician Training Simulator
2348,1630,VA,Operation and Maintenance,True,c,Natural Language Processing,False,False,Candidate generative application,Deep-Learning approaches to develop candidate lists of terms for use in text searches 
2814,1004,TREAS,Operation and Maintenance,True,c,Natural Language Processing,True,True,Explicit negation,Taxpayer Services Chatbot
2816,1002,TREAS,Operation and Maintenance,True,c,Natural Language Processing,True,True,Explicit negation,Employee Resource Center (ERC) Chatbot
2817,1005,TREAS,Operation and Maintenance,True,d,Unknown,True,True,Explicit negation,Winnie Chatbot for Employee IT FAQs
3306,250,DOE,Operation and Maintenance,True,c,Generative AI,True,True,Candidate generative application,PARSGPT
3333,273,DOE,Operation and Maintenance,True,c,Generative AI,True,True,Candidate generative application,AskOEDI
3347,288,DOE,Operation and Maintenance,True,c,Generative AI,True,True,Candidate generative application,INL AI Virtual Assitant (AiVA)
3351,292,DOE,Operation and Maintenance,True,c,Generative AI,True,True,Candidate generative application,AskPRIMR
3356,298,DOE,Operation and Maintenance,True,c,Generative AI,True,True,Candidate generative application,Energy Wizard
3359,301,DOE,Operation and Maintenance,True,c,Generative AI,True,True,Candidate generative application,ChatGPT Enterprise
3360,302,DOE,Operation and Maintenance,True,c,Generative AI,True,True,Candidate generative application,Argo
3362,304,DOE,Operation and Maintenance,True,c,Generative AI,True,True,Candidate generative application,AskGDR
 ```

## Agency evidence

 ```csv
Sheet row,Agency,Case,Stage,Reported output
568,FRB,Body Worn Cameras Data Management System,b) Pilot – The use case has been deployed in a limited test or pilot capacity.,Text versions of spoken word
618,HHS,Document Review for Alignment with Executive Orders: Grant Materials,c) Deployed – The use case is being actively authorized or utilized to support the functions or mission of an agency.,"List of grants for program staff to review, with an initial assessment of compliance against executive orders and example passages from the grant materials for flagged grants.

Staff are only able to view grants associated with their program office. In addition to the short summary of the results from our AI processing, staff are presented with links to associated grant files to reference while doing their review and making grant compliance assessments."
843,HHS,AI Editing Tool,b) Pilot – The use case has been deployed in a limited test or pilot capacity.,AI-identified style and formatting issues
852,HHS,AI for Regulatory Review (AIRR) Pilot,b) Pilot – The use case has been deployed in a limited test or pilot capacity.,Preliminary administrative or review summary (available in Word format) for reviewers' verification and refinement
978,HHS,eSlate Bot,c) Deployed – The use case is being actively authorized or utilized to support the functions or mission of an agency.,"This tool outputs answers to questions about the quality of study section nomination slates of standing study section members, and if there are potential issues, allows the user to more closely examine the content of the nomination slate directly."
1283,DOL,Automatic Document Processing,c) Deployed – The use case is being actively authorized or utilized to support the functions or mission of an agency.,AI tool will extract data from the forms for further processing
1504,DOJ,Veritone Redact,c) Deployed – The use case is being actively authorized or utilized to support the functions or mission of an agency.,The AI system in Veritone Redact outputs recommendations and automated actions to support the redaction of sensitive information within audio and video files. It intelligently identifies personally identifiable information and other confidential content that may need to be redacted under legal exemptions. All suggested redactions are reviewed and approved by human staff to ensure compliance with legal standards.
1537,DOJ,Data & Analytics: Threat and Security Incident Monitoring,b) Pilot – The use case has been deployed in a limited test or pilot capacity.,Outputs vary by use case.
1778,DOJ,Acquisition Support Tool,c) Deployed – The use case is being actively authorized or utilized to support the functions or mission of an agency.,"Plain-language summaries, references to regulations, and simplified guidance that users can apply as part of their own professional judgment. The tool may suggest possible resources or interpretations, but the final decision-making authority rests entirely with a warranted Contracting Officer."
3211,STATE,AI Input in Translation,c) Deployed – The use case is being actively authorized or utilized to support the functions or mission of an agency.,Translated text in draft form.
3255,STATE,Walter:  Generative AI Support Bot,c) Deployed – The use case is being actively authorized or utilized to support the functions or mission of an agency.,"Responses to Tier 0 and Tier 1 requests via a virtual customer service agent based on current management, policies, directives, and other internal resources."
3264,STATE,TIP Report Research Translation,c) Deployed – The use case is being actively authorized or utilized to support the functions or mission of an agency.,"Informal, unofficial translations of PDFs and Microsoft word documents. Each document includes a watermark denoting that the AI translation is unofficial and must be reviewed by a human."
3337,DOE,AI for Intelligent Automation,c) Deployed – The use case is being actively authorized or utilized to support the functions or mission of an agency.,Completion of forms for human validation and approval.
 ```

## Events

 ```csv
Service,Interval,Start,End,Days,Observed change,Interpretation limit,Sources
Google Search,Limited experiment to US rollout,2023-05-25 00:00:00,2024-05-14 00:00:00,355,Google expanded access from Search Labs to a general US rollout.,Product milestones cannot establish how managerial confidence changed.,"A, B"
Google Search,US rollout to public update,2024-05-14 00:00:00,2024-05-30 00:00:00,16,Google reported limits on queries that would trigger an overview.,Exact error and intervention dates are unknown. This is a reporting interval.,"B, C"
Apple,BBC complaint coverage to beta restriction,2024-12-14 00:00:00,2025-01-16 00:00:00,33,Apple paused news and entertainment summaries in a beta release.,Coverage may follow the complaint. A beta release does not establish universal withdrawal.,"D, E, F"
MyCity,Investigation to follow-up,2024-03-29 00:00:00,2024-04-02 00:00:00,4,New York City kept the chatbot available with an amended warning.,Observation ends at follow-up. Four days is a lower bound on persistence.,"G, H"
ChatGPT,Rollout completion to rollback announcement,2025-04-25 00:00:00,2025-04-29 00:00:00,4,OpenAI reverted to an earlier GPT-4o version after excessive agreement with users.,The service continued. The interval begins before an established incident date.,"I, J"
 ```

## Benchmarks

 ```csv
Setting,Measure,Value,Unit,Interpretation,Source
Nigerian fintech,Fraud detection,87.5,Per cent,Share reporting AI use. Categories may overlap. The report does not establish autonomous approval rights or isolate GenAI.,K
Nigerian fintech,Customer service or chatbots,62.5,Per cent,Share reporting AI use. Categories may overlap. The report does not establish autonomous approval rights or isolate GenAI.,K
Nigerian fintech,Credit scoring or risk modelling,37.5,Per cent,Share reporting AI use. Categories may overlap. The report does not establish autonomous approval rights or isolate GenAI.,K
Nigerian fintech,Customer onboarding or KYC,37.5,Per cent,Share reporting AI use. Categories may overlap. The report does not establish autonomous approval rights or isolate GenAI.,K
Edo State,Overall assessment effect,0.31,Standard deviations,The randomised study tested the combined tutoring programme with teacher guidance. It cannot isolate the impact of oversight.,L
Automation experiment,Patterns 0 and 2,0.66,Cohen’s d,The magnitude of trust loss exceeded the gain in the paired comparison. Both contrasts come from one experiment. Neither measures decision rights.,M
Automation experiment,Patterns 5 and 7,0.62,Cohen’s d,The magnitude of trust loss exceeded the gain in the paired comparison. Both contrasts come from one experiment. Neither measures decision rights.,M
 ```

## Sources

 ```csv
Key,Publisher,Evidence,Source type,URL
A,Google,Search Labs sign-up opens for generative search experiments,Provider,https://blog.google/products-and-platforms/products/search/search-generative-ai-tips/
B,Google,AI Overviews rollout in the United States,Provider,https://blog.google/products-and-platforms/products/search/generative-ai-google-search-may-2024/
C,Google,AI Overviews query restrictions and technical changes,Provider,https://blog.google/products-and-platforms/products/search/ai-overviews-update-may-2024/
D,Apple,Initial release of notification summaries on 28 October 2024,Provider,https://www.apple.com/uk/newsroom/2024/10/apple-intelligence-is-available-today-on-iphone-ipad-and-mac/
E,The Guardian,BBC complaint about inaccurate news summaries,Reporting,https://www.theguardian.com/media/2024/dec/14/bbc-says-it-has-complained-to-apple-over-ai-generated-fake-news-attributed-to-broadcaster
F,iDownloadBlog,News and entertainment restriction in iOS 18.3 beta 3,Technical reporting,https://www.idownloadblog.com/2025/01/16/ios-183-disables-apple-intelligence-notification-summaries/
G,City of New York,MyCity pilot announced on 16 October 2023,Operator,https://www.nyc.gov/mayors-office/news/2023/10/mayor-adams-releases-first-of-its-kind-plan-responsible-artificial-intelligence-use-nyc
H,The Markup,Follow-up on investigation of chatbot advice to businesses,Investigation,https://themarkup.org/artificial-intelligence/2024/04/02/malfunctioning-nyc-ai-chatbot-still-active-despite-widespread-evidence-its-encouraging-illegal-behavior
I,OpenAI,Rollout chronology and mitigation of sycophancy,Provider,https://openai.com/index/expanding-on-sycophancy/
J,OpenAI,Confirmation of model rollback,Provider,https://openai.com/index/sycophancy-in-gpt-4o/
K,Central Bank of Nigeria,"Fintech report, chart on AI application areas",Survey report,https://www.cbn.gov.ng/Out/2026/CCD/CBN_FINTECH_REPORT_.pdf
L,World Bank,"From Chalkboards to Chatbots, overall intent-to-treat estimate",Randomised trial,https://documents1.worldbank.org/curated/en/099548105192529324/pdf/IDU-c09f40d8-9ff8-42dc-b315-591157499be7.pdf
M,Human Factors,"Toward Quantifying Trust Dynamics, Figure 10",Experimental study,https://pmc.ncbi.nlm.nih.gov/articles/PMC10374998/
 ```

## Protocol

# Evidence protocol

## Sampling and separation

The US Office of Management and Budget files are a census of the rows in the three pinned releases. They exclude undisclosed activity. The 2024 CSV parses to 1,757 records although the repository overview reports 2,133. The commercial workbook has 45 distinct agency labels, while the overview refers to 46 submissions. Use the actual files for reproduction and resolve coverage with the publisher before population inference. Do not inflate counts or equate the files to complete agency populations.

The case comparison is purposive. On 28 December 2026 targeted searches covered agent permissions, auto-review, payment confirmation, generative AI filing rules and human verification. Official product and court records were preferred. The US examples came from reviewing descriptions of review, approval, intervention and final authority in deployed and pilot generative AI rows with explicit clearance for public reporting. Rules sharing an organisation or a document are dependent. The 31 rows do not represent 31 observed changes. The separate event table records five intervals across four services. It cannot identify changes in organisational rights.

## How to read the tables

- The source register pins the original files. Row numbers start at one and include headings. For CSV use logical record numbers including the header. Commercial reporting retains source order. OMB keys refer to the individual 2025 sheet, columns M through O for the rationale, benefits and output.
- Stage a denotes pre-deployment, b pilot, c deployed and d retired. Impact a denotes high, b presumed high subsequently reclassified and c not high. Disclosure a means no withholding. Codes b through d have been masked in the release. Missing disclosure is unknown. The 858 source GenAI labels include eight suppressed rows. Other fields retain original response wording, including inconsistencies. Earlier oversight and appeal excerpts are shortened for screening.
- Normalise agency abbreviation and case title. Ignore case, replace punctuation with spaces and trim. Require a unique pair in each file. Missing links remain unknown. Exact name means identical original title. An agency can split, rename or consolidate a service. Validate candidate pairs against bureau, task, beneficiary and output before estimating transitions.
- The full linkage yields 860 potential pairs. Four have restricted flags and are omitted from the public crosswalk. None enters the 352 operational comparison. Explicit release restricts to code a. The sensitivity table changes one condition at a time. Marker expressions and manual exclusions are visible in the script. Their purpose is screening. They cannot identify all generative systems.
- Benchmark figures refer to the population and units identified in each source. Do not pool the Nigerian tutoring trial, fintech adoption shares, trust experiments or administrative files.

## Coding a change

Record the task, initiating actor, authorised action, gatekeeper, trigger, affected party, reviewer, challenge route and reversal owner at both time points. Use unknown for missing fields. Approval means human consent before commitment. Review means checking without assuming a veto. Advice supplies information. Execution performs a bounded task. Exception routes flagged cases. Machine review delegates screening. Disclosure and conditional use are procedural constraints. These categories have no numeric ordering.

For a confirmed withdrawal require a dated grant, evidence the system could act without fresh approval, a dated change and evidence the same action now requires a person. Distinguish model substitution, technical repair, service closure, reporting change and continued operation. For each suspected failure seek an independent account and a comparable non-failure period. No incident attribution follows from a retirement code.

## Independent challenge

A second researcher should code the sources blind to the proposed interpretation. Save each judgement separately and report disagreement by field, raw agreement and chance-corrected agreement where estimable. Retain unresolved cases. Validate false negatives with a random sample of unscreened rows. Compare within agency and task. Treat dates known only to fall within a reporting period as interval censored. Treat continuing activity as right censored. No timing model should use launch-to-report intervals as failure-to-reversal delays.

This is retrospective exploratory work. Freeze a prospective protocol before evaluating new cases. Do not infer causal effects, prevalence or novelty from the discovery set.

## Findings

# What changes when an organisation withdraws AI?

The key outcome is whether a particular action now requires someone else's permission. An organisation can replace a model without changing that permission. It can also retain a model while requiring a person to approve every consequential action.

## A retirement can conceal continued use

In the 2024 US inventory, Department of Homeland Security records 82 to 84 cover commercial generation of text, images and code. The corresponding 2025 individual entries in rows 2013 to 2015 are retired. Yet the agency answers yes to drafting and code generation in commercial rows 128 and 133. Image editing in row 126 is a less precise match for generation.

This is evidence of continuing related functions at agency level. A different bureau, procurement arrangement or reporting convention could explain it. We cannot identify the same users, the same vendor or an identical grant of authority. Count these as three related retirements within one agency. Do not infer that a failure caused them.

## Selecting survivors changes the apparent result

Among 352 uniquely name-linked cases initially labelled Operation and Maintenance, 250 are subsequently deployed, 58 retired, 14 in earlier stages and 30 missing a stage. Of the 58 retirements, 57 lack a subsequent technology class. Requiring a reported class reduces observed retirements from 58 of 352 to one of 262. Even with identical names, 51 of 52 retirements lack a class. This concerns all AI.

All 27 subsequently labelled generative AI in the operational subset are deployed. That apparent persistence is uninformative about earlier generative AI survival. A separate earlier-text search flagged 206 records. Of 114 linked, 24 were initially operational. Reading those 24 found three explicit negations, one proposed revision and one classification task. The remaining 19 candidates include four retirements. Three belong to the single DHS example above. The fourth concerns migration work that could have concluded normally. Do not estimate a hazard from this screen.

## A person can approve a policy while a machine approves the next action

Compare R2 and R3 with R4 in the documentary register. Claude Code and Codex offer automated checks over proposed actions. Microsoft describes different approval routes for content changes and payments within one product. A model can carry out the work while another model screens it. R17 reports that experienced users both auto-approve more often and interrupt more frequently. The aggregate pattern challenges the assumption that fewer prompts mean less supervision. It does not establish how the same person would behave under random assignment.

The Department of Labor entry in row 1283 is a useful organisational comparison. A flagged change of circumstances triggers human review while other forms proceed automatically. The unit of analysis is the decision on a specified form. A blanket label such as “automated benefits” would misstate the record.

## Accountability can follow deployment

Of 858 source records classified as generative AI, 252 are deployed and 15 are both deployed and high impact. Ten of the 15 report ongoing work on fail-safes and appeals. Four report a fail-safe and mark appeal inapplicable. One reports neither field. Nine of the ten in progress belong to Justice. Removing that agency leaves one of six in progress. The result is highly clustered. Missing and inapplicable answers are distinct from absence.

These observations put a strong prerequisite claim at risk. Deployment can coexist with unfinished reported mechanisms. They do not establish that people ceded final authority before responsibility was assigned. Agency classifications also require technical checking.

## What would change the conclusion?

[Algorithm aversion](https://pubmed.ncbi.nlm.nih.gov/25401381/) concerns individual choices after error. [Types and levels of automation](https://www.cs.uml.edu/~holly/91.550/papers/sheridan-autonomy.pdf) already distinguish processing stages. [IS delegation theory](https://aisel.aisnet.org/misq/vol45/iss1/12/) already addresses agentic artefacts. The extension to test is whether organisations shift the location of review after failure while preserving execution rights.

Collect matched decisions before and after a documented error. Compare the same task, stakes and available actions. If human sign-off returns consistently and substitutions disappear after reconciling reporting changes, the proposed explanation loses support. No speed asymmetry has yet been established.

## Direct links to supporting files

The tables above contain the results. For reanalysis, the complete public extracts and code are pinned to the archived commit.

* Benchmarks/Benchmarks.csv https://raw.githubusercontent.com/Imomazin/research-projects/dc4e4f1fbb8451a741f1435bc0612a6d0dfa50b9/Asymmetry%20of%20Delegation/Benchmarks/Benchmarks.csv
* Benchmarks/Design.csv https://raw.githubusercontent.com/Imomazin/research-projects/dc4e4f1fbb8451a741f1435bc0612a6d0dfa50b9/Asymmetry%20of%20Delegation/Benchmarks/Design.csv
* Benchmarks/Events.csv https://raw.githubusercontent.com/Imomazin/research-projects/dc4e4f1fbb8451a741f1435bc0612a6d0dfa50b9/Asymmetry%20of%20Delegation/Benchmarks/Events.csv
* Benchmarks/Sources.csv https://raw.githubusercontent.com/Imomazin/research-projects/dc4e4f1fbb8451a741f1435bc0612a6d0dfa50b9/Asymmetry%20of%20Delegation/Benchmarks/Sources.csv
* Findings.md https://raw.githubusercontent.com/Imomazin/research-projects/dc4e4f1fbb8451a741f1435bc0612a6d0dfa50b9/Asymmetry%20of%20Delegation/Findings.md
* Methods/Documentary sources.csv https://raw.githubusercontent.com/Imomazin/research-projects/dc4e4f1fbb8451a741f1435bc0612a6d0dfa50b9/Asymmetry%20of%20Delegation/Methods/Documentary%20sources.csv
* Methods/Inventory sources.csv https://raw.githubusercontent.com/Imomazin/research-projects/dc4e4f1fbb8451a741f1435bc0612a6d0dfa50b9/Asymmetry%20of%20Delegation/Methods/Inventory%20sources.csv
* Methods/Protocol.md https://raw.githubusercontent.com/Imomazin/research-projects/dc4e4f1fbb8451a741f1435bc0612a6d0dfa50b9/Asymmetry%20of%20Delegation/Methods/Protocol.md
* Methods/Reproduce.py https://raw.githubusercontent.com/Imomazin/research-projects/dc4e4f1fbb8451a741f1435bc0612a6d0dfa50b9/Asymmetry%20of%20Delegation/Methods/Reproduce.py
* Methods/Verify.py https://raw.githubusercontent.com/Imomazin/research-projects/dc4e4f1fbb8451a741f1435bc0612a6d0dfa50b9/Asymmetry%20of%20Delegation/Methods/Verify.py
* README.md https://raw.githubusercontent.com/Imomazin/research-projects/dc4e4f1fbb8451a741f1435bc0612a6d0dfa50b9/Asymmetry%20of%20Delegation/README.md
* Study Three/Agency evidence.csv https://raw.githubusercontent.com/Imomazin/research-projects/dc4e4f1fbb8451a741f1435bc0612a6d0dfa50b9/Asymmetry%20of%20Delegation/Study%20Three/Agency%20evidence.csv
* Study Three/Baseline audit.csv https://raw.githubusercontent.com/Imomazin/research-projects/dc4e4f1fbb8451a741f1435bc0612a6d0dfa50b9/Asymmetry%20of%20Delegation/Study%20Three/Baseline%20audit.csv
* Study Three/Candidate links.csv https://raw.githubusercontent.com/Imomazin/research-projects/dc4e4f1fbb8451a741f1435bc0612a6d0dfa50b9/Asymmetry%20of%20Delegation/Study%20Three/Candidate%20links.csv
* Study Three/Commercial reporting.csv https://raw.githubusercontent.com/Imomazin/research-projects/dc4e4f1fbb8451a741f1435bc0612a6d0dfa50b9/Asymmetry%20of%20Delegation/Study%20Three/Commercial%20reporting.csv
* Study Three/Current inventory.csv https://raw.githubusercontent.com/Imomazin/research-projects/dc4e4f1fbb8451a741f1435bc0612a6d0dfa50b9/Asymmetry%20of%20Delegation/Study%20Three/Current%20inventory.csv
* Study Three/Decision rules.csv https://raw.githubusercontent.com/Imomazin/research-projects/dc4e4f1fbb8451a741f1435bc0612a6d0dfa50b9/Asymmetry%20of%20Delegation/Study%20Three/Decision%20rules.csv
* Study Three/Earlier inventory.csv https://raw.githubusercontent.com/Imomazin/research-projects/dc4e4f1fbb8451a741f1435bc0612a6d0dfa50b9/Asymmetry%20of%20Delegation/Study%20Three/Earlier%20inventory.csv
* Study Three/Safeguards.csv https://raw.githubusercontent.com/Imomazin/research-projects/dc4e4f1fbb8451a741f1435bc0612a6d0dfa50b9/Asymmetry%20of%20Delegation/Study%20Three/Safeguards.csv
* Study Three/Sensitivity.csv https://raw.githubusercontent.com/Imomazin/research-projects/dc4e4f1fbb8451a741f1435bc0612a6d0dfa50b9/Asymmetry%20of%20Delegation/Study%20Three/Sensitivity.csv

End of evidence release A.
