When Procurement Rankings Reverse

Abstract

Two analysts can use the same procurement records and the same search rule yet disagree about which group of public buyers ranks higher. We trace one such reversal to the way analysts combine tender, award and party records. Among 519 tenders published in 2023, a narrow search for artificial intelligence terms identified 3.94% of notices from Romanian authorities and 3.17% from European Union bodies. Linking awards and parties separately to each tender produced 9,858 rows. Counting these rows put European Union bodies ahead, at 0.81% against 0.41%. The change arose because each tender acquired a weight equal to the number of record combinations it generated. Five tenders accounted for 47.01% of all joined rows. The same operation raised the recorded share of open procedures from 44.32% to 80.72%. Removing one ambiguous term from a broader search changed the direction of the resulting distortion. We show how to recover tender-level comparisons and distinguish variation in purchasing from variation in record structure.

Keywords: public procurement, administrative data, measurement validity, record linkage, implicit weighting, artificial intelligence

1. Introduction

A procurement analyst is asked which group of public buyers more frequently mentions artificial intelligence in its notices. A search of a 2023 extract places Romanian authorities ahead of European Union bodies. A colleague links the same notices to awards and parties, runs the same search and obtains the opposite ranking. Both analysts can trace every observation to a valid tender identifier. Where did the reversal enter the comparison?

Consider a tender with two awards and three parties. Linking both lists on the tender identifier yields six combinations. An analyst who counts each combination gives that notice six opportunities to contribute to the result. A notice with one award and one party contributes once. The procedure code, description and estimate of the first tender appear six times even if none of those fields has changed. Routine checks for broken identifiers will pass.

The legal framework for procurement and the Open Contracting Data Standard shape how purchasers describe a process and how analysts can retrieve it [1, 2]. The standard allows several awards and several parties within a process. A common identifier establishes that two records belong to the same process. By itself, it says little about which party received which award. The distinction matters for any analyst aggregating records across stages of a purchase.

We ask two questions. Under what conditions can combining records reverse a comparison between buyer groups? How does the direction of the distortion depend on the characteristic being counted? We hold the underlying extract fixed and vary the way it is assembled. We also change one term in the search vocabulary while holding the join fixed. This separates the effect of linking records from the effect of classifying text.

The study contributes an empirical account of how these two decisions interact. The relational operation is familiar [3, 4]. The procurement consequence is less obvious. The same operation can push a measure upwards, drive another downwards and reverse a comparison between groups. A dashboard that reports more records after a join can offer an apparently richer description of the market even as a handful of tenders come to dominate its results.

2. What a procurement indicator measures

2.1 The unit behind the comparison

Studies of corruption risk combine observable procurement characteristics into indicators that require interpretation [5, 6]. Political competition, tenure and the discretion available to officials can affect supplier selection and procurement outcomes [7, 8, 9, 10]. Administrative competence can also affect what a buyer achieves with a given budget [11]. Consequently, a difference in recorded procedures cannot by itself distinguish deliberate favouritism from administrative inefficiency [12].

The gap between formal rules and practice matters when comparing jurisdictions [13]. Digital publication can make purchasing more visible [14, 15], while electronic procurement can change the process being observed [16]. A researcher interested in delivery also needs evidence beyond the winning bid, since award terms and subsequent performance may diverge [17]. We keep tender and award observations separate for this reason.

A comparison of procedures asks how often a buyer used a particular route to market. Its natural unit here is a tender. A comparison of award sizes concerns awards, and a comparison of market participation might require distinct suppliers. A data table can support all three questions only if the analyst retains the keys and changes the aggregation rule for each question. The distinction between a variable and a unit of observation is central to the organisation of reusable data [18].

The extract is an administrative record of publication activity [19]. Its usefulness depends on the question asked, including whether a missing field is material to that question [20]. Open data research distinguishes the release of records from the stewardship needed to make them usable [21, 22, 23]. For replication, retain the original identifiers, the version of the schema, the date of extraction and the selection rules alongside each derived measure [24, 25].

2.2 Why a text indicator is a demanding test

A procedure code supplies a useful benchmark because it can be read directly from a structured field. A text indicator introduces another choice. The analyst must decide which phrases qualify. We use AI procurement because managerial research distinguishes the acquisition of resources from the capability to use them [26, 27]. The difference matters even if every observation is counted correctly.

Readiness concerns the resources and arrangements that precede adoption [27, 28]. Studies of strategy, adoption and business value examine what firms then do with those resources [29, 30, 31, 32]. A buyer’s description of a server for model training provides evidence about a planned use. To establish that the server changed decision making, a researcher would need to know which tasks staff delegated and which they retained [33, 34]. A system may help an analyst assess options while leaving authority with the analyst [35, 36, 37].

This distinction affects how we code public purchases. Work on public administration separates design and deployment from the exercise of bureaucratic discretion [38, 39, 40, 41]. A health agency might procure an analytical tool during policy development or use it in decisions about individual cases [42, 43]. The latter use raises questions about fairness, accountability and regulation [44, 45, 46]. Data governance, traceability and responsible design each require evidence about how the agency used the tool after purchase [47, 48, 49].

Survey respondents can report whether staff have the skills to operate a system and whether managers are willing to change established routines [50, 51]. Notices rarely answer either question. Conversely, a notice fixes the terms in which a buyer described the requirement at the time. Comparing the two sources can reveal a change in scope. To evaluate public value, the researcher must then establish whose experience changed and how [52, 53].

The immediate outcome in this study is whether a notice contains a specified term. A second outcome records whether a reviewer considers that use to refer to AI. A third outcome, operational use, would require separate evidence. A ranking based on the first outcome may change at either of the next two stages. This is why the empirical comparison retains the initial matches alongside the contextual decisions.

Text analysis requires a definition of the target concept before a search rule can be evaluated [54, 55, 56]. We distinguish a literal match, an explicit reference to AI and evidence of operational use. Conflating these outcomes introduces a measurement error that may vary across buyers [57]. Differences in language, abbreviations and document conventions warrant separate reporting [58]. A change in vocabulary alone could shift the measured series even if purchasing were stable [59].

3. Records and method

3.1 A fixed extract

The analysis uses three linked files of 2023 procurement records. The tender file contains 519 rows with unique tender keys and unique contracting process identifiers. Buyer identifier prefixes distinguish 189 records for European Union bodies (EU) and 330 for Romanian authorities (RO). Romania is an EU member state. The labels distinguish types of contracting body in the extract, rather than two mutually exclusive geographic regions. The original selection query and release version could not be established. The comparisons describe these records and carry no sampling weights for a wider population.

We checked every child key against the tender register. All 1,090 award rows and all 1,500 party rows linked to an observed tender. Of the 519 tenders, 406 had at least one award record and all had at least one party record. Party roles comprised 676 buyer rows and 824 supplier rows. A party row is a recorded role within a process. It need not identify a distinct organisation across the extract.

Table 1. From tenders to record combinations

Buyer group | Tenders | Award rows | Party rows | Joined rows | Rows per tender
EU bodies | 189 | 264 | 465 | 2,089 | 11.05
Romanian authorities | 330 | 826 | 1,035 | 7,769 | 23.54
All | 519 | 1,090 | 1,500 | 9,858 | 18.99

Joined rows retain tenders without an award. Rows per tender divide joined rows by tenders within each group.

3.2 How a join assigns weights

Let Aᵢ denote the number of recorded awards and Pᵢ the number of party rows for tender i. We first left join awards to the tender register and then left join parties using the same parent key. A left join retains a tender even when a child file has no matching record. Each award row is paired with every party row for the same tender. The resulting number of rows is

wᵢ = max(1, Aᵢ) × max(1, Pᵢ).

For a binary characteristic yᵢ, such as an open procedure, the tender share is the mean of yᵢ. The joined share equals the sum of wᵢyᵢ divided by the sum of wᵢ. If the average number of rows among matching tenders exceeds the average for all tenders, the joined share rises. If it falls below that average, the joined share declines.

More precisely, within a buyer group with at least one match, the joined share equals the tender share multiplied by the ratio of the average weight among matches to the average weight in that group. A reversal requires the group with the lower initial share to have a sufficiently larger ratio. A large join alone cannot establish the direction of bias. If every tender generates the same number of rows within a group, its share is unchanged.

We checked this calculation in two ways. We counted the rows created by the two joins and independently calculated each tender’s weight from the sizes of its two child lists. The two methods agreed for every tender. The companion workbook uses the second method so that each multiplier can be inspected without storing thousands of repeated rows.

3.3 Indicators and comparison rules

We record whether the procedure field equals “open”. The main denominator includes all tender records, including 20 EU and 11 RO records with missing procedure codes. We also calculate shares among records with a known code. That comparison addresses the effect of missing codes separately from the effect of the join.

For each tender we concatenate its title and description and run two case-insensitive searches. The strict search targets technical phrases and abbreviations. The broad search adds general technology terms. Each search yields one binary flag per tender, regardless of the number of matches. We inspect every strict match in context and distinguish an explicit reference to AI from an incidental use. Appendix A specifies the vocabulary.

We repeat the broad search after removing the standalone dictionary entry “data”. We retain longer strict phrases such as “data mining”. This sensitivity analysis tests whether the change in the broad indicator depends on one common term. We also compare the separate effects of awards and parties, restrict the join to tenders with awards, cap the weight at ten and remove the five largest weights. The cap and deletion are diagnostic exercises. The tender-level result remains the reference for a tender-level question.

4. Results

4.1 A reversal with the same text rule

The strict search flagged six of 189 EU notices and 13 of 330 RO notices. The Romanian share exceeded the EU share by 0.76 percentage points before rounding. Once each award was paired with every party, the six EU notices contributed 17 matching rows and the 13 RO notices contributed 32. The Romanian group still supplied more matching rows. Its denominator, however, expanded much faster. The EU share now exceeded the Romanian share by 0.40 percentage points.

Table 2. Buyer comparisons under two counting rules

Indicator | EU tenders | RO tenders | EU joined rows | RO joined rows
Strict search | 6 (3.17%) | 13 (3.94%) | 17 (0.81%) | 32 (0.41%)
Broad search | 49 (25.93%) | 161 (48.79%) | 1,023 (48.97%) | 7,305 (94.03%)
Open procedure | 124 (65.61%) | 106 (32.12%) | 1,827 (87.46%) | 6,130 (78.90%)
Denominator | 189 | 330 | 2,089 | 7,769

The average EU tender generated 11.05 rows, compared with 2.83 among its strict matches. In the Romanian group the corresponding averages were 23.54 and 2.46. The multiplier for a matching notice relative to its group was therefore about 0.26 for EU bodies and 0.10 for Romanian authorities. Both shares fell. The larger relative fall in the Romanian group explains the change in order.

The reversal is specific to a word search. The two notices that explicitly referred to AI both came from EU bodies. That ranking survived the join. A league table presented as a comparison of actual AI adoption would therefore misrepresent both the classification and the unit of analysis.

4.2 An administrative indicator changes too

At the tender level, 230 of 519 records identified an open procedure. After joining both files, 7,957 of 9,858 rows carried that code. The increase from 44.32% to 80.72% requires no text classification. It is entirely attributable to the distribution of awards and parties across procedures. The difference between EU and RO open shares narrowed from 33.49 to 8.55 percentage points.

Restricting the calculation to records with known procedure codes changes the pooled tender share to 230/488 (47.13%) and the joined share to 7,957/9,816 (81.06%). Missing codes explain little of the distance between the two estimates. A researcher investigating why the dashboard shows such a large open share should first examine the unit behind the denominator.

Table 3. How each linkage changes the pooled shares

Counting rule | Rows | Open | Broad | Broad without data | Strict
Tender | 519 | 44.32% | 40.46% | 11.75% | 3.66%
Awards only¹ | 1,203 | 61.51% | 63.84% | 7.81% | 1.83%
Parties only | 1,500 | 56.47% | 54.47% | 10.20% | 2.67%
Both lists¹ | 9,858 | 80.72% | 84.48% | 4.48% | 0.50%
Inner join | 9,714 | 81.01% | 84.99% | 4.35% | 0.47%
Weight capped at ten | 1,774 | 56.88% | 53.49% | 10.48% | 2.76%
Five largest removed² | 5,224 | 77.20% | 70.71% | 8.46% | 0.94%
Remaining tenders² | 514 | 43.97% | 39.88% | 11.87% | 3.70%

¹ Each tender without a recorded award contributes one row before linking parties. ² The last two rows use the same 514 tenders. The first counts combinations and the second counts each tender once.

4.3 One word changes the direction of the effect

The broad vocabulary matched 210 tenders. Their share rose from 40.46% to 84.48% after joining. Removing the generic term “data” left 61 matches. Their share fell from 11.75% to 4.48% after joining. The direction therefore depends on which notices the vocabulary selects. The 149 notices lost when the term was removed supplied 7,886 of the 8,328 broad-match rows, or 94.69%.

Inspection of the five tenders generating the most rows explains why this term mattered. Four Romanian notices used “data” in administrative language concerning the deadline for submitting offers. The EU notice discussed ecological data. All five triggered the broad search solely through that word. These five tenders represented less than one per cent of notices and 47.01% of all combinations.

Table 4. The five largest contributions to the joined file

Tender key | Group | Procedure | Awards | Parties | Joined rows
id-3.6 | RO | Open | 71 | 20 | 1,420
id-7.0 | RO | Open | 82 | 17 | 1,394
id-2.15 | RO | Limited | 71 | 10 | 710
id-3.29 | RO | Open | 31 | 18 | 558
id-3.2 | EU | Open | 23 | 24 | 552

Deleting those five observations reduced the joined broad share to 70.71%. The comparable tender share for the remaining 514 notices was 39.88%. The difference persisted even after removing the most influential observations. Capping weights at ten also left the broad share well above its tender benchmark. Neither intervention recovers the intended unit as directly as counting one observation per tender.

4.4 What the strict matches actually describe

The strict search identified 19 of 519 tender texts (3.66%). Review of all 19 revealed 11 references to millilitres in medical purchases and six instances of the ordinary word ‘ai’ in Italian or Romanian. Word boundaries prevented substring matches but could not distinguish units or grammatical terms from technical abbreviations. Two texts (0.39% of the extract) clearly used AI in the intended sense.

The European Union Satellite Centre described a server for AI model training and inference. The European Food Safety Authority described additional provision under a contract covering AI technologies in a review process. Buying an input and increasing an existing commitment represent distinct decisions. Neither establishes that an AI system entered service.

The broader search flagged 210 records, including generic technology terms and ambiguous abbreviations. This is a screening count only. Neither search establishes recall because notices without a match were not independently classified. The vocabulary is predominantly English and may miss other languages. Rates of AI adoption cannot be estimated from these counts.

4.5 The financial consequence of counting repeated estimates

A tender estimate belongs to the parent record. When it is repeated across every combination, summing the new column produces a monetary total with no corresponding purchasing event. Table 5 separates the two currencies and compares like fields. The 26 tenders without an estimate are excluded from both monetary sums.

Table 5. Estimated amounts counted once and after joining

Currency | Estimates | Once per tender | Repeated across rows | Multiple
EUR | 163 | 943,577,497.00 | 42,967,429,499.00 | 45.54×
RON | 330 | 5,642,175,989.47 | 238,285,180,647.94 | 42.23×

These multiples measure arithmetic repetition. They cannot establish overpayment. Separate award totals also answer a different question. The award file contains EUR 4,718,245,072.59 and RON 116,626,005.15 in recorded amounts. Awards can refer to lots and framework arrangements, and their coverage differs from that of parent estimates. Only 42 of the 1,090 awards have a recorded date. Inferring savings or delivery performance would require reconciling those records individually.

5. Implications for procurement research

5.1 A reproducible comparison

An analyst preparing a dashboard can begin by writing the unit alongside each indicator. For the proportion of tenders using an open procedure, construct a register with one row per tender and compute the share before adding other files. Aggregate awards by tender and currency. Separately count parties by tender and role. Attach these summaries to the register and repeat the original calculation. If the share changes, investigate which records were excluded or repeated.

A team interested in awards should instead begin with the award file. A tender identifier can attach a procedure code to each award, but doing so changes the question to the proportion of awards associated with an open procedure. That is a legitimate quantity when stated explicitly. Pairing each award with every party introduces a further assumption about the relevance of each combination.

A buyer–supplier network requires stable supplier identifiers linked to awards [5, 9]. The accompanying workbook allows researchers to count records linked to a tender. Those counts do not establish how many independent suppliers competed. A network extension would require a separate check of party roles, entity resolution across notices and treatment of joint awards before calculating supplier concentration.

5.2 From a procurement signal to organisational evidence

Two hypothetical notices illustrate the coding boundary. A buyer seeking an adaptive business simulation of the kind developed for management learning [60] might explicitly mention AI while purchasing a training service. Another buyer might describe an optimisation exercise of the kind studied in quantum-driven business analytics [61] without using an AI term. The first notice could satisfy a text rule without establishing operational adoption. The second would need a technical specification before a reviewer could classify it. Neither example enters the reported counts.

For example, resilience tests for federated credit forecasting require observations on data quality and participation [62]. A contract for forecasting software cannot establish that those tests occurred. Similarly, work on trust during transitions to hybrid leadership [63] identifies a question best put to staff. Did supervisors explain how responsibilities would change? Researchers could link the procurement timeline to staff interviews, using the award date to anchor recall without assuming that the change occurred on that date.

These examples identify evidence that must come from outside a tender table. The first step is to preserve a reliable list of cases. Sampling from the joined rows would make the largest tender in Table 4 more than a thousand times as likely to be selected as a tender contributing one row. A follow-up interview programme built on that list would inherit the original weighting problem even if the interviews themselves were conducted carefully.

The 2023 observations precede the adoption of the EU AI Act [64]. A later comparison would require equivalent coverage of buyers and procurement categories, a consistent text rule and the date on which the relevant obligation applied to each case. A rise in explicit references could reflect changes in disclosure. Matching notices to specifications and subsequent deployment records would help distinguish a reporting change from a change in purchasing.

5.3 Limits of the comparison

The analysis identifies an arithmetic mechanism within one extract. It cannot establish how often procurement analysts make this error or how large the distortion is in other systems. Procedures, procurement categories, reporting conventions and publication thresholds may vary across buyers. The composition of these groups also differs. The comparison cannot isolate buyer preferences or the effect of a particular procurement rule.

The restricted dictionary is a diagnostic device. Removing “data” discards legitimate descriptions of data-intensive activity as well as incidental language. An improved classifier would require a multilingual validation sample, including notices that triggered neither rule. Such a study could evaluate classification error independently of record multiplication by sampling tender identifiers before expanding any linked tables.

6. Conclusion

Two groups changed places in a ranking because the same notices entered the denominator a different number of times. The mechanism also changed the apparent frequency of open procedures and multiplied monetary totals. A single word determined whether the broad search share rose or fell. The practical lesson is to publish the unit behind each measure, the number of distinct parent records and the distribution of rows those records generate. A reader can then distinguish a change in procurement behaviour from a change in how the data were assembled.

Appendix A. Search vocabulary

We searched concatenated titles and descriptions without regard to case for artificial intelligence, machine learning, deep learning, neural network, natural language processing, computer vision, predictive analytics, intelligent automation, cognitive computing, data mining, intelligent system and data science. AI, ML and NLP required word boundaries. We reviewed matching contexts for alternative meanings. The broader search also included software, information technology, IT (word boundaries), digital, cloud, automation, data, analytics, algorithm, robot and chatbot. It used substring matching for the unabbreviated terms. Each tender counted at most once per search. The workbook documents the matched tokens.

Data and declarations

The companion workbook contains tender keys, contracting process identifiers, screening decisions, award amounts and party roles. It reproduces the weighting comparisons from the three source files main.csv, awards.csv and parties.csv. A fresh search of the original text requires the source titles and descriptions. The workbook omits contact details, party names and free-text descriptions.

This analysis uses public administrative procurement records. It involved no recruitment of human participants. No specific funding or competing interests were declared for the source study.

References

[1] European Parliament and Council. (2014). Directive 2014/24/EU on public procurement. https://eur-lex.europa.eu/eli/dir/2014/24/oj/eng

[2] Open Contracting Partnership. Open Contracting Data Standard, release schema and reference, version 1.1. https://standard.open-contracting.org/latest/en/schema/

[3] Codd, E.F. (1970). A relational model of data for large shared data banks. Communications of the ACM, 13(6), 377–387. https://doi.org/10.1145/362384.362685

[4] Lenz, H.-J. & Shoshani, A. (1997). Summarizability in OLAP and statistical data bases. Proceedings of the Ninth International Conference on Scientific and Statistical Database Management, 132–143. https://www.sigmod.org/publications/dblp/db/conf/ssdbm/LenzS97.html

[5] Fazekas, M.; Kocsis, G. (2020). Uncovering High-Level Corruption: Cross-National Objective Corruption Risk Indicators Using Public Procurement Data. British Journal of Political Science, 50(1), 155-164. https://doi.org/10.1017/s0007123417000461

[6] Fazekas, M.; Tóth, I.J.; King, L.P. (2016). An Objective Corruption Risk Index Using Public Procurement Data. European Journal on Criminal Policy and Research, 22(3), 369-397. https://doi.org/10.1007/s10610-016-9308-z

[7] Coviello, D.; Gagliarducci, S. (2017). Tenure in Office and Public Procurement. American Economic Journal: Economic Policy, 9(3), 59-105. https://doi.org/10.1257/pol.20150426

[8] Broms, R.; Dahlström, C.; Fazekas, M. (2019). Political Competition and Public Procurement Outcomes. Comparative Political Studies, 52(9), 1259-1292. https://doi.org/10.1177/0010414019830723

[9] Baltrunaite, A.; Giorgiantonio, C.; Mocetti, S.; Orlando, T. (2021). Discretion and Supplier Selection in Public Procurement. The Journal of Law, Economics, and Organization, 37(1), 134-166. https://doi.org/10.1093/jleo/ewaa009

[10] Coviello, D., Guglielmo, A. & Spagnolo, G. (2018). The effect of discretion on procurement performance. Management Science, 64, 715–738. https://doi.org/10.1287/mnsc.2016.2628

[11] Decarolis, F., Giuffrida, L.M., Iossa, E., Mollisi, V. & Spagnolo, G. (2020). Bureaucratic competence and procurement outcomes. Journal of Law, Economics, and Organization, 36, 537–597. https://doi.org/10.1093/jleo/ewaa004

[12] Bandiera, O., Prat, A. & Valletti, T. (2009). Active and passive waste in government spending: Evidence from a policy experiment. American Economic Review, 99, 1278–1308. https://doi.org/10.1257/aer.99.4.1278

[13] Bosio, E.; Djankov, S.; Glaeser, E.; Shleifer, A. (2022). Public Procurement in Law and Practice. American Economic Review, 112(4), 1091-1117. https://doi.org/10.1257/aer.20200738

[14] Bertot, J. C., Jaeger, P. T., and Grimes, J. M. (2010). Using ICTs to create a culture of transparency: E-government and social media as openness and anti-corruption tools for societies. Government Information Quarterly, 27(3), 264-271. https://doi.org/10.1016/j.giq.2010.03.001

[15] Bauhr, M.; Czibik, Á.; de Fine Licht, J.; Fazekas, M. (2020). Lights on the shadows of public procurement: Transparency as an antidote to corruption. Governance, 33(3), 495-523. https://doi.org/10.1111/gove.12432

[16] Lewis-Faupel, S.; Neggers, Y.; Olken, B.A.; Pande, R. (2016). Can Electronic Procurement Improve Infrastructure Provision? Evidence from Public Works in India and Indonesia. American Economic Journal: Economic Policy, 8(3), 258-283. https://doi.org/10.1257/pol.20140258

[17] Decarolis, F. (2014). Awarding price, contract performance, and bids screening: Evidence from procurement auctions. American Economic Journal: Applied Economics, 6, 108–132. https://doi.org/10.1257/app.6.1.108

[18] Wickham, H. (2014). Tidy data. Journal of Statistical Software, 59(10), 1–23. https://doi.org/10.18637/jss.v059.i10

[19] Hand, D.J. (2018). Statistical challenges of administrative and transaction data. Journal of the Royal Statistical Society: Series A, 181, 555–605. https://doi.org/10.1111/rssa.12315

[20] Wang, R.Y.; Strong, D.M. (1996). Beyond Accuracy: What Data Quality Means to Data Consumers. Journal of Management Information Systems, 12(4), 5-33. https://doi.org/10.1080/07421222.1996.11518099

[21] Dawes, S.S. (2010). Stewardship and usefulness: Policy principles for information-based transparency. Government Information Quarterly, 27(4), 377-383. https://doi.org/10.1016/j.giq.2010.07.001

[22] Janssen, M.; Charalabidis, Y.; Zuiderwijk, A. (2012). Benefits, Adoption Barriers and Myths of Open Data and Open Government. Information Systems Management, 29(4), 258-268. https://doi.org/10.1080/10580530.2012.716740

[23] Gil-Garcia, J.R.; Dawes, S.S.; Pardo, T.A. (2018). Digital government and public management research: finding the crossroads. Public Management Review, 20(5), 633-646. https://doi.org/10.1080/14719037.2017.1327181

[24] Wilkinson, M.D.; Dumontier, M.; Aalbersberg, I.J.; Appleton, G.; Axton, M.; Baak, A.; Blomberg, N.; Boiten, J.W.; da Silva Santos, L.B.; Bourne, P.E. et al. (2016). The FAIR Guiding Principles for scientific data management and stewardship. Scientific Data, 3(1), 160018. https://doi.org/10.1038/sdata.2016.18

[25] Gebru, T., Morgenstern, J., Vecchione, B., Vaughan, J.W., Wallach, H., Daumé, H. III & Crawford, K. (2021). Datasheets for datasets. Communications of the ACM, 64(12), 86–92. https://doi.org/10.1145/3458723

[26] Berente, N., Gu, B., Recker, J., and Santhanam, R. (2021). Managing artificial intelligence. MIS Quarterly, 45(3), 1433-1450. https://doi.org/10.25300/misq/2021/16274

[27] Mikalef, P.; Gupta, M. (2021). Artificial intelligence capability: Conceptualization, measurement calibration, and empirical study on its impact on organizational creativity and firm performance. Information & Management, 58(3), 103434. https://doi.org/10.1016/j.im.2021.103434

[28] Jöhnk, J.; Weißert, M.; Wyrtki, K. (2021). Ready or Not, AI Comes— An Interview Study of Organizational AI Readiness Factors. Business & Information Systems Engineering, 63(1), 5-20. https://doi.org/10.1007/s12599-020-00676-7

[29] Borges, A.F.; Laurindo, F.J.; Spínola, M.M.; Gonçalves, R.F.; Mattos, C.A. (2021). The strategic use of artificial intelligence in the digital era: Systematic literature review and future research directions. International Journal of Information Management, 57, 102225. https://doi.org/10.1016/j.ijinfomgt.2020.102225

[30] Chatterjee, S.; Rana, N.P.; Dwivedi, Y.K.; Baabdullah, A.M. (2021). Understanding AI adoption in manufacturing and production firms using an integrated TAM-TOE model. Technological Forecasting and Social Change, 170, 120880. https://doi.org/10.1016/j.techfore.2021.120880

[31] Enholm, I.M.; Papagiannidis, E.; Mikalef, P.; Krogstie, J. (2022). Artificial Intelligence and Business Value: a Literature Review. Information Systems Frontiers, 24(5), 1709-1734. https://doi.org/10.1007/s10796-021-10186-w

[32] Collins, C.; Dennehy, D.; Conboy, K.; Mikalef, P. (2021). Artificial intelligence in information systems research: A systematic literature review and research agenda. International Journal of Information Management, 60, 102383. https://doi.org/10.1016/j.ijinfomgt.2021.102383

[33] Shrestha, Y.R.; Ben-Menahem, S.M.; von Krogh, G. (2019). Organizational Decision-Making Structures in the Age of Artificial Intelligence. California Management Review, 61(4), 66-83. https://doi.org/10.1177/0008125619862257

[34] Raisch, S.; Krakowski, S. (2021). Artificial Intelligence and Management: The Automation–Augmentation Paradox. Academy of Management Review, 46(1), 192-210. https://doi.org/10.5465/amr.2018.0072

[35] Jarrahi, M.H. (2018). Artificial intelligence and the future of work: Human-AI symbiosis in organizational decision making. Business Horizons, 61(4), 577-586. https://doi.org/10.1016/j.bushor.2018.03.007

[36] Shrestha, Y.R.; Krishna, V.; von Krogh, G. (2021). Augmenting organizational decision-making with deep learning algorithms: Principles, promises, and challenges. Journal of Business Research, 123, 588-603. https://doi.org/10.1016/j.jbusres.2020.09.068

[37] Enang, I., Mukala, P. & Nkereuwem, U. (2026). Authentic intelligence in digital strategy systems: A socio-technical analysis of human-accountable decision governance. Systems, 14(3), 259. https://doi.org/10.3390/systems14030259

[38] Wirtz, B.W.; Weyerer, J.C.; Geyer, C. (2019). Artificial Intelligence and the Public Sector—Applications and Challenges. International Journal of Public Administration, 42(7), 596-615. https://doi.org/10.1080/01900692.2018.1498103

[39] Zuiderwijk, A.; Chen, Y.C.; Salem, F. (2021). Implications of the use of artificial intelligence in public governance: A systematic literature review and a research agenda. Government Information Quarterly, 38(3), 101577. https://doi.org/10.1016/j.giq.2021.101577

[40] Desouza, K.C.; Dawson, G.S.; Chenok, D. (2020). Designing, developing, and deploying artificial intelligence systems: Lessons from and for the public sector. Business Horizons, 63(2), 205-213. https://doi.org/10.1016/j.bushor.2019.11.004

[41] Bullock, J.; Young, M.M.; Wang, Y.F. (2020). Artificial intelligence, bureaucratic form, and discretion in public service. Information Polity, 25(4), 491-506. https://doi.org/10.3233/ip-200223

[42] Sun, T.Q.; Medaglia, R. (2019). Mapping the challenges of Artificial Intelligence in the public sector: Evidence from public healthcare. Government Information Quarterly, 36(2), 368-383. https://doi.org/10.1016/j.giq.2018.09.008

[43] Valle-Cruz, D.; Criado, J.I.; Sandoval-Almazán, R.; Ruvalcaba-Gomez, E.A. (2020). Assessing the public policy-cycle framework in the age of artificial intelligence: From agenda-setting to policy evaluation. Government Information Quarterly, 37(4), 101509. https://doi.org/10.1016/j.giq.2020.101509

[44] Veale, M.; Van Kleek, M.; Binns, R. (2018). Fairness and Accountability Design Needs for Algorithmic Support in High-Stakes Public Sector Decision-Making. Proceedings of the 2018 CHI Conference on Human Factors in Computing Systems, 1-14. https://doi.org/10.1145/3173574.3174014

[45] Yeung, K. (2018). Algorithmic regulation: A critical interrogation. Regulation and Governance, 12(4), 505-523. https://doi.org/10.1111/rego.12158

[46] Janssen, M.; Kuk, G. (2016). The challenges and limits of big data algorithms in technocratic governance. Government Information Quarterly, 33(3), 371-377. https://doi.org/10.1016/j.giq.2016.08.011

[47] Janssen, M.; Brous, P.; Estevez, E.; Barbosa, L.S.; Janowski, T. (2020). Data governance: Organizing data for trustworthy Artificial Intelligence. Government Information Quarterly, 37(3), 101493. https://doi.org/10.1016/j.giq.2020.101493

[48] Kroll, J.A. (2021). Outlining Traceability. Proceedings of the 2021 ACM Conference on Fairness, Accountability, and Transparency, 758-771. https://doi.org/10.1145/3442188.3445937

[49] Mikalef, P.; Conboy, K.; Lundström, J.E.; Popovič, A. (2022). Thinking responsibly about responsible AI and ‘the dark side’ of AI. European Journal of Information Systems, 31(3), 257-268. https://doi.org/10.1080/0960085x.2022.2026621

[50] Mikalef, P.; Lemmer, K.; Schaefer, C.; Ylinen, M.; Fjørtoft, S.O.; Torvatn, H.Y.; Gupta, M.; Niehaves, B. (2022). Enabling AI capabilities in government agencies: A study of determinants for European municipalities. Government Information Quarterly, 39(4), 101596. https://doi.org/10.1016/j.giq.2021.101596

[51] Enang, I., Mukala, P., Okpanum, I.J., Ahmadu, A. & Kiplagat, P. (2025). Project management capability and resistance in cloud transformation: Configurational evidence from African e-commerce. Journal of Theoretical and Applied Electronic Commerce Research, 20(4), 329. https://doi.org/10.3390/jtaer20040329

[52] Bannister, F.; Connolly, R. (2014). ICT, public values and transformative government: A framework and programme for research. Government Information Quarterly, 31(1), 119-128. https://doi.org/10.1016/j.giq.2013.06.002

[53] Criado, J.I.; Gil-Garcia, J.R. (2019). Creating public value through smart technologies and strategies. International Journal of Public Sector Management, 32(5), 438-450. https://doi.org/10.1108/ijpsm-07-2019-0178

[54] Grimmer, J.; Stewart, B.M. (2013). Text as Data: The Promise and Pitfalls of Automatic Content Analysis Methods for Political Texts. Political Analysis, 21(3), 267-297. https://doi.org/10.1093/pan/mps028

[55] Gentzkow, M.; Kelly, B.; Taddy, M. (2019). Text as Data. Journal of Economic Literature, 57(3), 535-574. https://doi.org/10.1257/jel.20181020

[56] Adcock, R. & Collier, D. (2001). Measurement validity: A shared standard for qualitative and quantitative research. American Political Science Review, 95, 529–546. https://doi.org/10.1017/s0003055401003100

[57] Jacobs, A.Z.; Wallach, H. (2021). Measurement and Fairness. Proceedings of the 2021 ACM Conference on Fairness, Accountability, and Transparency, 375-385. https://doi.org/10.1145/3442188.3445901

[58] Bender, E.M.; Friedman, B. (2018). Data Statements for Natural Language Processing: Toward Mitigating System Bias and Enabling Better Science. Transactions of the Association for Computational Linguistics, 6, 587-604. https://doi.org/10.1162/tacl_a_00041

[59] Lazer, D.; Kennedy, R.; King, G.; Vespignani, A. (2014). The Parable of Google Flu: Traps in Big Data Analysis. Science, 343(6176), 1203-1205. https://doi.org/10.1126/science.1248506

[60] Enang, I. & Omeihe, K.O. (2025). Real-time, adaptive AI-driven business simulation: Design science research on a dynamic learning platform. Working paper. https://gala.gre.ac.uk/id/eprint/54468/

[61] Enang, I. & Omeihe, K.O. (2025). Quantum-driven business analytics: An experimental investigation of performance impact on strategic decision-making. Working paper. https://gala.gre.ac.uk/id/eprint/54467/

[62] Enang, I.J., Leevy, J.L., Billion-Polak, P. & Khoshgoftaar, T.M. (2026). Resilience of federated learning for credit risk forecasting under heterogeneity, label noise and partial participation. IEEE Access, 14, 160122–160135. https://doi.org/10.1109/ACCESS.2026.3743719

[63] Enang, I.; Okpanum, I.J.; Omeihe, K.O.; Omeihe, I.; Elinwa, T.; Babatope, V.O. (2026). Keeping trust when leaders go hybrid: a phase map and playbook for sustaining follower trust. Strategy & Leadership, 1-20. https://doi.org/10.1108/sl-10-2025-0339

[64] European Parliament and Council. (2024). Regulation (EU) 2024/1689 laying down harmonised rules on artificial intelligence. https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng

