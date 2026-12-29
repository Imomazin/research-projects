# Which buyers face review?
Exploratory replication, 29 December 2026

## Run
Use Python 3.11+, pandas 2.2.3 and NumPy 2.x. Unzip Panel.zip into a new directory and run python Reproduce.py there. No internet is needed. Slim holds the selected columns of all 631,990 rows. Source-year and row order recover the original row from the numbered annual snapshot. The full 94-partition project is separate. Of these 22 source-years, 18 already appear there. Do not add both totals. The other four are Sell2Wales (8,889 rows). Expected contains results. Tables receives the rerun. Compare the ten analysis tables plus three screening tables with the archived outputs. Provenance is a source manifest, not a statistical output.

## Attribution and scope
Contains public sector information licensed under the Open Government Licence v3.0 https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/ . Via Open Contracting Partnership Data Registry, publication 39 Scottish Procurement and Commercial Directorate, 41 Find a Tender, 128 Contracts Finder and 119 Sell2Wales. For each see https://data.open-contracting.org/en/publication/ followed by the number. Expected/Provenance.csv contains annual retrieval and snapshot URLs and original compressed SHA-256 digests. The archive retains hashed buyer ID (first 20 hexadecimal characters of SHA-256), procurement method, main category, award and party counts, product weight and zero-based source order. Missing method/category becomes unknown. Use buyer keys within file only. No contact details or rankings of named buyers. Annual files are compiled publication partitions, not necessarily the year of contract signature. Systems can overlap. Treat every 2026 snapshot as incomplete and coverage in other years as potentially selective.

## Choose the denominator before measuring a decision
Each buyer ID needs 30 known methods (open, direct, selective, limited), with 80% coverage. Public-service category and threshold alternatives are separate. At least 20 IDs are required for a comparison. Sell2Wales falls short in all four primary files. Its absence from decision counts is a finding about eligibility. Comparisons are within each file only. The 2,354 buyer-file observations can include the same authority more than once. Review rules below are simulations. No agency implementation, impropriety, procurement performance, or causal effect is inferred.

1. Direct screen. Adapted from OCP Red Flags in Public Procurement, R013 p. 36, https://www.open-contracting.org/wp-content/uploads/2024/12/OCP2024-RedFlagProcurement.pdf#page=36 . A recorded direct code is a deliberately narrow proxy. OCP describes a buyer-level proportion and an illustrative threshold. It does not prescribe our coding or sample. Use a strict greater-than comparison with 30% of ALL recorded processes, including unknowns in the denominator only. Treat this as a lower bound on a coded share. Compare direct plus limited separately. Unknown methods need not be competitive. For every buyer compare unit counts against max(1,awards) times max(1,parties). Entries and exits are directional. Changed is their sum. After minus initial is their difference. Thresholds also tests known-only denominators, different years and 19 cutoffs. Guaranteed counts flips surviving even when every unknown can be included or excluded on either side of the comparison. It is a sufficient lower bound. Check upper and lower shares against the threshold. Screening shows optional outlier fences Q3+1.5 IQR with linear quantiles, greater-or-equal. A zero fence degenerates and can flag all observations. Exclude or qualify these before discussing fences. Never mix fixed and relative results.

2. Capacity simulation. Rank buyers by ascending open share among known methods. Distinguish product weight from either left join alone. The two lowest-fifth lists have integer size K=ceil(N/5). Forced is the smallest number of replacements needed even when ties maximise overlap. One replacement means one buyer exits and another enters. Fractional budget instead divides exactly 0.2N places evenly across cutoff ties. Reallocated is half the L1 distance of inclusion probabilities. These answers differ. Decision.py checks the overlap algorithm against exhaustive four-buyer examples. Verify.py independently checks all integer budgets for the main sample using the maximum of zero, the deficit in common eligible candidates, required members of either list excluded from the other list's possible members and the excess of the union of required members over K. Capacity.csv reports all K. Drop largest removes the maximum product-weight process for each eligible buyer from BOTH rates, resolving ties by first input order. Eligibility remains fixed. Normalised is the algebraic process-count control, not a new empirical observation.

3. Bounds and randomisation. Bounds.csv counts non-tied buyer pairs reversing and a subset with disjoint feasible intervals even after treating all missing methods as open or otherwise. Wide means a baseline gap of at least 10 percentage points. Shuffle and Frequencies show 999 conditional random reallocations of fixed open counts across the observed weight classes within buyer using a multivariate hypergeometric draw. The upper tail is (1+number of draws at least as high as observed)/(999+1). This diagnoses whether uneven weights alone can produce churn. No random assignment, no causal claim, no unadjusted discovery claims across many files. Do not apply the shuffle to the direct screen.

## Tables
Coverage and Eligible document denominators. Buyer audit has one row per eligible key. one, aw, pt, weight, cap denote original, award-only, party-only, joint and cap-ten counts. Suffix k restricts to known methods and x to open. Prefix r is a ratio on the known support. lo and hi are bounds across missing methods. baseDrop and productDrop delete one record. Chance fields are fractional inclusion probabilities. Boards calculates aggregate shares on the exact eligible sample, plus equal-buyer and median absolute changes. The two-point column is exploratory. Cutoffs uses open share strictly below a fixed benchmark. Screen records supplies direct and alternative numerator counts. Review includes alternative budgets, criteria and categories. Sum only within an explicitly defined rule. Different systems, thresholds and outcomes share rows. Do not treat these observations or their pairs as independent.

Design.md describes initial exploratory rules. The direct screen, exact tie checks and shuffle were added after initial review. No preregistration. Report adverse cases and sensitivity. The original 519-row paper supplies motivation. Only one original OCID matched the 94 archives. No claim of exact sampling-frame replication.

## Boards.csv

File,Category,Minimum,Coverage,Buyers,Rule,Capacity,Fractional budget,Reallocated,Share,Integer budget,Forced,Forced share,known,rows,Base,Joined,Change pp,average buyer pp,typical absolute pp,same group pp
41-2021,All,30,0.8,29,Product,0.2,5.800000000000001,0.0,0.0,6,0,0.0,6616,26509,0.8601874244256348,0.8147421630389678,-4.5445261386666935,4.0283623334972924,0.0,False
41-2022,All,30,0.8,43,Product,0.2,8.6,1.0,0.1162790697674418,9,1,0.1111111111111111,7789,39810,0.871742200539222,0.8801306204471239,0.8388419907901845,5.069744431937987,2.58156028368795,True
41-2023,All,30,0.8,39,Product,0.2,7.800000000000001,2.8000000000000007,0.358974358974359,8,3,0.375,7004,49407,0.8672187321530554,0.6529641548768393,-21.425457727621612,5.654613009164029,2.734107997265889,False
41-2024,All,30,0.8,64,Product,0.2,12.8,1.8000000000000007,0.140625,13,2,0.1538461538461538,7125,85505,0.6586666666666666,0.6002222092275306,-5.844445743913607,4.708010442466607,2.266089688175104,False
41-2025,All,30,0.8,195,Product,0.2,39.0,3.0,0.0769230769230769,39,3,0.0769230769230769,15465,242639,0.26834788231490464,0.2084372256727072,-5.991065664219744,2.5997214456730195,1.7394568890001239,False
41-2026,All,30,0.8,389,Product,0.2,77.80000000000001,12.099999999999994,0.1555269922879176,78,12,0.1538461538461538,35563,332830,0.2681719764924219,0.3379352822762371,6.976330578381518,10.491265158547149,6.00482779723251,False
39-2021,All,30,0.8,29,Product,0.2,5.800000000000001,4.0,0.689655172413793,6,4,0.6666666666666666,1140,9004,0.8324561403508772,0.8746112838738338,4.215514352295657,2.2594382555725505,4.514783462151895,False
39-2022,All,30,0.8,22,Product,0.2,4.4,1.4000000000000004,0.3181818181818182,5,2,0.4,1022,7890,0.7534246575342466,0.6915082382762991,-6.191641925794745,0.13953165000093873,9.017865283656286,False
39-2023,All,30,0.8,29,Product,0.2,5.800000000000001,3.1999999999999997,0.5517241379310343,6,3,0.5,1158,9835,0.7469775474956822,0.769598373157092,2.262082566140977,0.2824624890038849,9.760765550239237,False
39-2024,All,30,0.8,25,Product,0.2,5.0,1.0,0.2,5,1,0.2,1026,11549,0.6705653021442495,0.4822928392068577,-18.827246293739176,-9.681198920368702,9.488760692261788,False
39-2025,All,30,0.8,38,Product,0.2,7.6,3.6000000000000005,0.4736842105263158,8,4,0.5,1571,14161,0.6753660089115213,0.6855448061577573,1.0178797246235938,-6.18424088073881,7.636911434042001,True
39-2026,All,30,0.8,49,Product,0.2,9.8,5.199999999999999,0.5306122448979591,10,5,0.5,2217,20142,0.7068110058637799,0.5899116274451395,-11.68993784186404,-9.522539888278326,12.013662474771003,False
128-2021,All,30,0.8,267,Product,0.2,53.400000000000006,2.5999999999999943,0.0486891385767789,54,2,0.037037037037037,23077,46835,0.2857823807253976,0.2559410697128216,-2.9841311012575975,-0.5982113558509928,0.70925931076684,False
128-2022,All,30,0.8,261,Product,0.2,52.2,1.1000000000000014,0.0210727969348659,53,1,0.0188679245283018,24308,55181,0.2889583676155998,0.3250394157409253,3.608104812532553,-0.36778429515314615,0.6654835847382468,False
128-2023,All,30,0.8,258,Product,0.2,51.6,3.3999999999999986,0.065891472868217,52,3,0.0576923076923076,24858,54621,0.2908520395848419,0.26169422017172883,-2.915781941311307,-0.7206463131785069,1.0881457252425022,False
128-2024,All,30,0.8,286,Product,0.2,57.2,3.2666666666666657,0.057109557109557,58,3,0.0517241379310344,28417,79852,0.24689446458106062,0.3885563292090367,14.166186462797608,0.19041674720778687,0.9293901322474392,False
128-2025,All,30,0.8,195,Product,0.2,39.0,0.0,0.0,39,0,0.0,16460,43519,0.17345078979343864,0.1905834233323376,1.713263353889896,1.4406902450302312,0.34000611246944,True
128-2026,All,30,0.8,136,Product,0.2,27.200000000000003,0.0,0.0,28,0,0.0,11732,32650,0.08949880668257756,0.06597243491577336,-2.3526371766804206,-0.054254426906607804,0.0,False

## Bounds.csv

File,Buyers,Pairs,Reversed,Guaranteed,Wide reversed,Wide pairs
41-2021,29,351,15,8,10,321
41-2022,43,810,41,25,17,703
41-2023,39,680,64,41,35,566
41-2024,64,1904,120,61,65,1584
41-2025,195,18395,1806,694,753,12572
41-2026,389,74725,10958,5315,5581,56803
39-2021,29,406,72,1,33,244
39-2022,22,230,50,5,21,159
39-2023,29,405,116,32,60,260
39-2024,25,299,73,6,30,175
39-2025,38,702,212,47,111,479
39-2026,49,1173,343,74,156,663
128-2021,267,34099,962,250,184,26176
128-2022,261,32634,990,226,242,24477
128-2023,258,32455,1029,228,230,24906
128-2024,286,39911,1675,467,331,28392
128-2025,195,17812,844,222,92,9900
128-2026,136,6463,151,56,18,2514

## Coverage.csv

File,Records,Buyer present,Known,Open,Buyer IDs
41-2021,21586,21586,18145,12780,5704
41-2022,24354,24354,20971,15107,6159
41-2023,23884,23884,20798,14666,6170
41-2024,25563,25563,21998,13194,6527
41-2025,50049,50046,39876,14637,6481
41-2026,79760,79750,66914,22617,5907
39-2021,7540,7540,5592,4555,497
39-2022,7995,7995,5975,4639,523
39-2023,7620,7620,6160,4401,545
39-2024,7527,7527,6102,4266,531
39-2025,8028,8028,6563,4590,519
39-2026,8565,8565,7205,5128,505
128-2021,63976,63976,52322,23430,8853
128-2022,65616,65616,53294,22511,8987
128-2023,70853,70853,57108,23682,10108
128-2024,73931,73931,60950,23154,10004
128-2025,46051,46051,37973,11072,6940
128-2026,30203,30203,24858,3473,4410
119-2023,3331,3331,2333,2078,288
119-2024,2984,2984,1928,1656,256
119-2025,2221,2221,1826,1444,217
119-2026,353,353,254,163,64

## Screening.csv

File,Coding,Rule,Buyers,Base cut,Product cut,Initial,After,Entry,Exit,Changed,Zero fence
128-2021,Direct,Fixed,267,0.3,0.3,27,26,0,1,1,0
128-2021,Direct,Frozen fence,267,0.38675213675213677,0.38675213675213677,18,17,1,2,3,0
128-2021,Direct,Moving fence,267,0.38675213675213677,0.3637566137566137,18,17,1,2,3,0
128-2021,Direct plus limited,Fixed,267,0.3,0.3,61,60,2,3,5,0
128-2021,Direct plus limited,Frozen fence,267,0.6960594315245477,0.6960594315245477,13,13,2,2,4,0
128-2021,Direct plus limited,Moving fence,267,0.6960594315245477,0.7009498853586635,13,13,2,2,4,0
128-2022,Direct,Fixed,261,0.3,0.3,32,35,4,1,5,0
128-2022,Direct,Frozen fence,261,0.39473684210526316,0.39473684210526316,23,22,1,2,3,0
128-2022,Direct,Moving fence,261,0.39473684210526316,0.4098360655737705,23,21,1,3,4,0
128-2022,Direct plus limited,Fixed,261,0.3,0.3,58,61,4,1,5,0
128-2022,Direct plus limited,Frozen fence,261,0.6132075471698113,0.6132075471698113,18,16,1,3,4,0
128-2022,Direct plus limited,Moving fence,261,0.6132075471698113,0.625,18,14,0,4,4,0
128-2023,Direct,Fixed,258,0.3,0.3,38,43,5,0,5,0
128-2023,Direct,Frozen fence,258,0.42017790262172283,0.42017790262172283,26,25,1,2,3,0
128-2023,Direct,Moving fence,258,0.42017790262172283,0.437817439936084,26,23,0,3,3,0
128-2023,Direct plus limited,Fixed,258,0.3,0.3,55,62,7,0,7,0
128-2023,Direct plus limited,Frozen fence,258,0.6935399159663866,0.6935399159663866,13,14,2,1,3,0
128-2023,Direct plus limited,Moving fence,258,0.6935399159663866,0.7080091937765204,13,14,2,1,3,0
128-2024,Direct,Fixed,286,0.3,0.3,53,51,2,4,6,0
128-2024,Direct,Frozen fence,286,0.5460258152173912,0.5460258152173912,16,18,4,2,6,0
128-2024,Direct,Moving fence,286,0.5460258152173912,0.5581447963800905,16,15,1,2,3,0
128-2024,Direct plus limited,Fixed,286,0.3,0.3,83,81,4,6,10,0
128-2024,Direct plus limited,Frozen fence,286,0.9255952380952381,0.9255952380952381,1,1,0,0,0,0
128-2024,Direct plus limited,Moving fence,286,0.9255952380952381,0.9005884825556957,1,2,1,0,1,0
128-2025,Direct,Fixed,195,0.3,0.3,25,26,1,0,1,0
128-2025,Direct,Frozen fence,195,0.3144132653061224,0.3144132653061224,24,22,0,2,2,0
128-2025,Direct,Moving fence,195,0.3144132653061224,0.3306836248012719,24,22,0,2,2,0
128-2025,Direct plus limited,Fixed,195,0.3,0.3,39,37,1,3,4,0
128-2025,Direct plus limited,Frozen fence,195,0.5145123416339012,0.5145123416339012,23,19,0,4,4,0
128-2025,Direct plus limited,Moving fence,195,0.5145123416339012,0.4679258241758242,23,25,3,1,4,0
128-2026,Direct,Fixed,136,0.3,0.3,10,10,0,0,0,0
128-2026,Direct,Frozen fence,136,0.09960087082728591,0.09960087082728591,18,16,0,2,2,0
128-2026,Direct,Moving fence,136,0.09960087082728591,0.08539809247356417,18,18,2,2,4,0
128-2026,Direct plus limited,Fixed,136,0.3,0.3,15,15,0,0,0,0
128-2026,Direct plus limited,Frozen fence,136,0.20010964912280702,0.20010964912280702,20,21,1,0,1,0
128-2026,Direct plus limited,Moving fence,136,0.20010964912280702,0.1899671052631579,20,21,1,0,1,0
39-2021,Direct,Fixed,29,0.3,0.3,0,0,0,0,0,1
39-2021,Direct,Frozen fence,29,0.0,0.0,29,29,0,0,0,1
39-2021,Direct,Moving fence,29,0.0,0.0,29,29,0,0,0,1
39-2021,Direct plus limited,Fixed,29,0.3,0.3,0,0,0,0,0,0
39-2021,Direct plus limited,Frozen fence,29,0.19230769230769232,0.19230769230769232,1,2,2,1,3,0
39-2021,Direct plus limited,Moving fence,29,0.19230769230769232,0.06979695431472081,1,4,3,0,3,0
39-2022,Direct,Fixed,22,0.3,0.3,0,1,1,0,1,0
39-2022,Direct,Frozen fence,22,0.024671052631578948,0.024671052631578948,4,6,2,0,2,0
39-2022,Direct,Moving fence,22,0.024671052631578948,0.12567024128686327,4,3,1,2,3,0
39-2022,Direct plus limited,Fixed,22,0.3,0.3,4,2,1,3,4,0
39-2022,Direct plus limited,Frozen fence,22,0.469315159574468,0.469315159574468,2,1,0,1,1,0
39-2022,Direct plus limited,Moving fence,22,0.469315159574468,0.53175992581643,2,1,0,1,1,0
39-2023,Direct,Fixed,29,0.3,0.3,0,1,1,0,1,0
39-2023,Direct,Frozen fence,29,0.05208333333333333,0.05208333333333333,2,9,7,0,7,0
39-2023,Direct,Moving fence,29,0.05208333333333333,0.1950354609929078,2,3,1,0,1,0
39-2023,Direct plus limited,Fixed,29,0.3,0.3,5,2,0,3,3,0
39-2023,Direct plus limited,Frozen fence,29,0.39692307692307693,0.39692307692307693,4,1,0,3,3,0
39-2023,Direct plus limited,Moving fence,29,0.39692307692307693,0.40362065810740755,4,1,0,3,3,0
39-2024,Direct,Fixed,25,0.3,0.3,1,6,5,0,5,0
39-2024,Direct,Frozen fence,25,0.2702702702702703,0.2702702702702703,1,6,5,0,5,0
39-2024,Direct,Moving fence,25,0.2702702702702703,0.6637596899224807,1,1,0,0,0,0
39-2024,Direct plus limited,Fixed,25,0.3,0.3,8,9,4,3,7,0
39-2024,Direct plus limited,Frozen fence,25,0.6045751633986929,0.6045751633986929,1,2,2,1,3,0
39-2024,Direct plus limited,Moving fence,25,0.6045751633986929,0.682578019247529,1,1,1,1,2,0
39-2025,Direct,Fixed,38,0.3,0.3,0,3,3,0,3,0
39-2025,Direct,Frozen fence,38,0.08712557603686635,0.08712557603686635,2,18,16,0,16,0
39-2025,Direct,Moving fence,38,0.08712557603686635,0.46069930316614394,2,1,0,1,1,0
39-2025,Direct plus limited,Fixed,38,0.3,0.3,14,10,3,7,10,0
39-2025,Direct plus limited,Frozen fence,38,0.733886721017381,0.733886721017381,1,1,0,0,0,0
39-2025,Direct plus limited,Moving fence,38,0.733886721017381,0.6064675179440504,1,2,1,0,1,0
39-2026,Direct,Fixed,49,0.3,0.3,0,6,6,0,6,0
39-2026,Direct,Frozen fence,49,0.07352941176470587,0.07352941176470587,3,20,17,0,17,0
39-2026,Direct,Moving fence,49,0.07352941176470587,0.46875,3,1,1,3,4,0
39-2026,Direct plus limited,Fixed,49,0.3,0.3,10,9,7,8,15,0
39-2026,Direct plus limited,Frozen fence,49,0.4903288201160541,0.4903288201160541,0,1,1,0,1,0
39-2026,Direct plus limited,Moving fence,49,0.4903288201160541,0.5698376623376622,0,1,1,0,1,0
41-2021,Direct,Fixed,29,0.3,0.3,0,0,0,0,0,1
41-2021,Direct,Frozen fence,29,0.0,0.0,29,29,0,0,0,1
41-2021,Direct,Moving fence,29,0.0,0.0,29,29,0,0,0,1
41-2021,Direct plus limited,Fixed,29,0.3,0.3,11,8,0,3,3,0
41-2021,Direct plus limited,Frozen fence,29,1.5032679738562091,1.5032679738562091,0,0,0,0,0,0
41-2021,Direct plus limited,Moving fence,29,1.5032679738562091,0.8814195037507213,0,4,4,0,4,0
41-2022,Direct,Fixed,43,0.3,0.3,0,0,0,0,0,1
41-2022,Direct,Frozen fence,43,0.0,0.0,43,43,0,0,0,1
41-2022,Direct,Moving fence,43,0.0,0.0,43,43,0,0,0,1
41-2022,Direct plus limited,Fixed,43,0.3,0.3,10,7,0,3,3,0
41-2022,Direct plus limited,Frozen fence,43,0.5662393162393162,0.5662393162393162,7,5,0,2,2,0
41-2022,Direct plus limited,Moving fence,43,0.5662393162393162,0.4150087537800413,7,6,0,1,1,0
41-2023,Direct,Fixed,39,0.3,0.3,0,0,0,0,0,1
41-2023,Direct,Frozen fence,39,0.0,0.0,39,39,0,0,0,1
41-2023,Direct,Moving fence,39,0.0,0.0,39,39,0,0,0,1
41-2023,Direct plus limited,Fixed,39,0.3,0.3,12,7,0,5,5,0
41-2023,Direct plus limited,Frozen fence,39,0.8323863636363635,0.8323863636363635,2,2,1,1,2,0
41-2023,Direct plus limited,Moving fence,39,0.8323863636363635,0.4604544053213254,2,4,3,1,4,0
41-2024,Direct,Fixed,64,0.3,0.3,0,0,0,0,0,1
41-2024,Direct,Frozen fence,64,0.0,0.0,64,64,0,0,0,1
41-2024,Direct,Moving fence,64,0.0,0.0,64,64,0,0,0,1
41-2024,Direct plus limited,Fixed,64,0.3,0.3,30,26,2,6,8,0
41-2024,Direct plus limited,Frozen fence,64,2.076810176125244,2.076810176125244,0,0,0,0,0,0
41-2024,Direct plus limited,Moving fence,64,2.076810176125244,2.042655227456341,0,0,0,0,0,0
41-2025,Direct,Fixed,195,0.3,0.3,99,98,5,6,11,0
41-2025,Direct,Frozen fence,195,1.6607981220657275,1.6607981220657275,0,0,0,0,0,0
41-2025,Direct,Moving fence,195,1.6607981220657275,1.6417112299465242,0,0,0,0,0,0
41-2025,Direct plus limited,Fixed,195,0.3,0.3,161,153,2,10,12,0
41-2025,Direct plus limited,Frozen fence,195,1.537022639052945,1.537022639052945,0,0,0,0,0,0
41-2025,Direct plus limited,Moving fence,195,1.537022639052945,1.6847001898547749,0,0,0,0,0,0
41-2026,Direct,Fixed,389,0.3,0.3,185,163,6,28,34,0
41-2026,Direct,Frozen fence,389,1.3033088235294117,1.3033088235294117,0,0,0,0,0,0
41-2026,Direct,Moving fence,389,1.3033088235294117,1.2395232253472064,0,0,0,0,0,0
41-2026,Direct plus limited,Fixed,389,0.3,0.3,300,259,7,48,55,0
41-2026,Direct plus limited,Frozen fence,389,1.496709998395121,1.496709998395121,0,0,0,0,0,0
41-2026,Direct plus limited,Moving fence,389,1.496709998395121,1.6765716248711784,0,0,0,0,0,0

## Thresholds.csv

Coding,Period,Denominator,Threshold percent,Buyers,Initial,After,Entry,Exit,Changed,Guaranteed
Direct,All,All,5,2354,1101,1104,62,59,121,28.0
Direct,All,All,10,2354,880,899,68,49,117,51.0
Direct,All,All,15,2354,743,746,62,59,121,67.0
Direct,All,All,20,2354,632,631,55,56,111,70.0
Direct,All,All,25,2354,542,535,43,50,93,53.0
Direct,All,All,30,2354,470,469,39,40,79,54.0
Direct,All,All,35,2354,422,394,26,54,80,51.0
Direct,All,All,40,2354,362,344,23,41,64,44.0
Direct,All,All,45,2354,322,299,21,44,65,37.0
Direct,All,All,50,2354,277,263,20,34,54,35.0
Direct,All,All,55,2354,238,223,23,38,61,38.0
Direct,All,All,60,2354,189,182,25,32,57,38.0
Direct,All,All,65,2354,165,151,15,29,44,32.0
Direct,All,All,70,2354,129,114,9,24,33,23.0
Direct,All,All,75,2354,96,92,12,16,28,15.0
Direct,All,All,80,2354,66,69,8,5,13,7.0
Direct,All,All,85,2354,47,56,11,2,13,4.0
Direct,All,All,90,2354,23,29,9,3,12,6.0
Direct,All,All,95,2354,9,11,3,1,4,1.0
Direct,All,Known,5,2354,1118,1123,61,56,117,
Direct,All,Known,10,2354,909,926,73,56,129,
Direct,All,Known,15,2354,775,780,70,65,135,
Direct,All,Known,20,2354,662,670,74,66,140,
Direct,All,Known,25,2354,572,579,64,57,121,
Direct,All,Known,30,2354,499,511,60,48,108,
Direct,All,Known,35,2354,450,448,48,50,98,
Direct,All,Known,40,2354,395,379,37,53,90,
Direct,All,Known,45,2354,350,331,31,50,81,
Direct,All,Known,50,2354,309,291,23,41,64,
Direct,All,Known,55,2354,271,248,25,48,73,
Direct,All,Known,60,2354,231,206,21,46,67,
Direct,All,Known,65,2354,191,172,18,37,55,
Direct,All,Known,70,2354,155,134,13,34,47,
Direct,All,Known,75,2354,126,108,5,23,28,
Direct,All,Known,80,2354,101,91,6,16,22,
Direct,All,Known,85,2354,78,72,7,13,20,
Direct,All,Known,90,2354,47,49,6,4,10,
Direct,All,Known,95,2354,22,25,5,2,7,
Direct,Earlier,All,5,1780,765,782,44,27,71,9.0
Direct,Earlier,All,10,1780,588,622,46,12,58,18.0
Direct,Earlier,All,15,1780,471,497,45,19,64,25.0
Direct,Earlier,All,20,1780,384,407,42,19,61,37.0
Direct,Earlier,All,25,1780,321,338,31,14,45,25.0
Direct,Earlier,All,30,1780,275,290,27,12,39,21.0
Direct,Earlier,All,35,1780,243,239,17,21,38,21.0
Direct,Earlier,All,40,1780,205,205,18,18,36,22.0
Direct,Earlier,All,45,1780,181,179,13,15,28,17.0
Direct,Earlier,All,50,1780,149,153,15,11,26,13.0
Direct,Earlier,All,55,1780,128,129,15,14,29,16.0
Direct,Earlier,All,60,1780,106,106,14,14,28,19.0
Direct,Earlier,All,65,1780,93,90,10,13,23,18.0
Direct,Earlier,All,70,1780,78,75,8,11,19,13.0
Direct,Earlier,All,75,1780,61,59,8,10,18,9.0
Direct,Earlier,All,80,1780,41,43,6,4,10,6.0
Direct,Earlier,All,85,1780,28,34,7,1,8,3.0
Direct,Earlier,All,90,1780,15,17,4,2,6,4.0
Direct,Earlier,All,95,1780,7,9,2,0,2,0.0
Direct,Earlier,Known,5,1780,777,797,44,24,68,
Direct,Earlier,Known,10,1780,610,644,49,15,64,
Direct,Earlier,Known,15,1780,496,525,48,19,67,
Direct,Earlier,Known,20,1780,403,433,55,25,80,
Direct,Earlier,Known,25,1780,337,370,47,14,61,
Direct,Earlier,Known,30,1780,289,318,39,10,49,
Direct,Earlier,Known,35,1780,260,279,33,14,47,
Direct,Earlier,Known,40,1780,224,227,25,22,47,
Direct,Earlier,Known,45,1780,195,199,24,20,44,
Direct,Earlier,Known,50,1780,167,171,16,12,28,
Direct,Earlier,Known,55,1780,146,146,17,17,34,
Direct,Earlier,Known,60,1780,125,120,15,20,35,
Direct,Earlier,Known,65,1780,106,102,11,15,26,
Direct,Earlier,Known,70,1780,91,86,8,13,21,
Direct,Earlier,Known,75,1780,79,71,3,11,14,
Direct,Earlier,Known,80,1780,63,57,5,11,16,
Direct,Earlier,Known,85,1780,47,46,6,7,13,
Direct,Earlier,Known,90,1780,30,31,4,3,7,
Direct,Earlier,Known,95,1780,16,15,1,2,3,
Direct,Partial,All,5,574,336,322,18,32,50,19.0
Direct,Partial,All,10,574,292,277,22,37,59,33.0
Direct,Partial,All,15,574,272,249,17,40,57,42.0
Direct,Partial,All,20,574,248,224,13,37,50,33.0
Direct,Partial,All,25,574,221,197,12,36,48,28.0
Direct,Partial,All,30,574,195,179,12,28,40,33.0
Direct,Partial,All,35,574,179,155,9,33,42,30.0
Direct,Partial,All,40,574,157,139,5,23,28,22.0
Direct,Partial,All,45,574,141,120,8,29,37,20.0
Direct,Partial,All,50,574,128,110,5,23,28,22.0
Direct,Partial,All,55,574,110,94,8,24,32,22.0
Direct,Partial,All,60,574,83,76,11,18,29,19.0
Direct,Partial,All,65,574,72,61,5,16,21,14.0
Direct,Partial,All,70,574,51,39,1,13,14,10.0
Direct,Partial,All,75,574,35,33,4,6,10,6.0
Direct,Partial,All,80,574,25,26,2,1,3,1.0
Direct,Partial,All,85,574,19,22,4,1,5,1.0
Direct,Partial,All,90,574,8,12,5,1,6,2.0
Direct,Partial,All,95,574,2,2,1,1,2,1.0
Direct,Partial,Known,5,574,341,326,17,32,49,
Direct,Partial,Known,10,574,299,282,24,41,65,
Direct,Partial,Known,15,574,279,255,22,46,68,
Direct,Partial,Known,20,574,259,237,19,41,60,
Direct,Partial,Known,25,574,235,209,17,43,60,
Direct,Partial,Known,30,574,210,193,21,38,59,
Direct,Partial,Known,35,574,190,169,15,36,51,
Direct,Partial,Known,40,574,171,152,12,31,43,
Direct,Partial,Known,45,574,155,132,7,30,37,
Direct,Partial,Known,50,574,142,120,7,29,36,
Direct,Partial,Known,55,574,125,102,8,31,39,
Direct,Partial,Known,60,574,106,86,6,26,32,
Direct,Partial,Known,65,574,85,70,7,22,29,
Direct,Partial,Known,70,574,64,48,5,21,26,
Direct,Partial,Known,75,574,47,37,2,12,14,
Direct,Partial,Known,80,574,38,34,1,5,6,
Direct,Partial,Known,85,574,31,26,1,6,7,
Direct,Partial,Known,90,574,17,18,2,1,3,
Direct,Partial,Known,95,574,6,10,4,0,4,
Direct plus limited,All,All,5,2354,1581,1490,11,102,113,54.0
Direct plus limited,All,All,10,2354,1378,1292,34,120,154,72.0
Direct plus limited,All,All,15,2354,1221,1136,34,119,153,80.0
Direct plus limited,All,All,20,2354,1058,999,49,108,157,88.0
Direct plus limited,All,All,25,2354,966,897,40,109,149,91.0
Direct plus limited,All,All,30,2354,876,808,44,112,156,97.0
Direct plus limited,All,All,35,2354,796,724,34,106,140,98.0
Direct plus limited,All,All,40,2354,725,656,34,103,137,91.0
Direct plus limited,All,All,45,2354,656,595,37,98,135,91.0
Direct plus limited,All,All,50,2354,588,529,31,90,121,84.0
Direct plus limited,All,All,55,2354,529,463,24,90,114,80.0
Direct plus limited,All,All,60,2354,467,421,29,75,104,77.0
Direct plus limited,All,All,65,2354,425,376,26,75,101,74.0
Direct plus limited,All,All,70,2354,368,331,29,66,95,64.0
Direct plus limited,All,All,75,2354,308,291,35,52,87,54.0
Direct plus limited,All,All,80,2354,245,247,34,32,66,36.0
Direct plus limited,All,All,85,2354,195,202,30,23,53,26.0
Direct plus limited,All,All,90,2354,137,153,27,11,38,19.0
Direct plus limited,All,All,95,2354,82,98,24,8,32,14.0
Direct plus limited,All,Known,5,2354,1592,1517,13,88,101,
Direct plus limited,All,Known,10,2354,1406,1328,27,105,132,
Direct plus limited,All,Known,15,2354,1245,1174,42,113,155,
Direct plus limited,All,Known,20,2354,1102,1056,61,107,168,
Direct plus limited,All,Known,25,2354,993,948,55,100,155,
Direct plus limited,All,Known,30,2354,913,872,61,102,163,
Direct plus limited,All,Known,35,2354,839,793,59,105,164,
Direct plus limited,All,Known,40,2354,767,712,54,109,163,
Direct plus limited,All,Known,45,2354,708,648,49,109,158,
Direct plus limited,All,Known,50,2354,635,580,42,97,139,
Direct plus limited,All,Known,55,2354,583,508,36,111,147,
Direct plus limited,All,Known,60,2354,521,454,32,99,131,
Direct plus limited,All,Known,65,2354,466,409,29,86,115,
Direct plus limited,All,Known,70,2354,427,373,30,84,114,
Direct plus limited,All,Known,75,2354,377,323,21,75,96,
Direct plus limited,All,Known,80,2354,318,282,16,52,68,
Direct plus limited,All,Known,85,2354,265,243,21,43,64,
Direct plus limited,All,Known,90,2354,202,193,16,25,41,
Direct plus limited,All,Known,95,2354,143,151,18,10,28,
Direct plus limited,Earlier,All,5,1780,1129,1077,9,61,70,32.0
Direct plus limited,Earlier,All,10,1780,952,912,30,70,100,37.0
Direct plus limited,Earlier,All,15,1780,820,788,28,60,88,40.0
Direct plus limited,Earlier,All,20,1780,691,670,35,56,91,43.0
Direct plus limited,Earlier,All,25,1780,616,590,31,57,88,46.0
Direct plus limited,Earlier,All,30,1780,551,525,30,56,86,48.0
Direct plus limited,Earlier,All,35,1780,494,459,19,54,73,45.0
Direct plus limited,Earlier,All,40,1780,439,412,21,48,69,42.0
Direct plus limited,Earlier,All,45,1780,393,375,28,46,74,44.0
Direct plus limited,Earlier,All,50,1780,341,329,26,38,64,39.0
Direct plus limited,Earlier,All,55,1780,301,283,18,36,54,36.0
Direct plus limited,Earlier,All,60,1780,263,251,21,33,54,36.0
Direct plus limited,Earlier,All,65,1780,233,224,22,31,53,37.0
Direct plus limited,Earlier,All,70,1780,208,204,22,26,48,32.0
Direct plus limited,Earlier,All,75,1780,183,178,21,26,47,29.0
Direct plus limited,Earlier,All,80,1780,145,152,23,16,39,22.0
Direct plus limited,Earlier,All,85,1780,113,126,21,8,29,15.0
Direct plus limited,Earlier,All,90,1780,81,91,16,6,22,12.0
Direct plus limited,Earlier,All,95,1780,50,64,16,2,18,7.0
Direct plus limited,Earlier,Known,5,1780,1137,1097,11,51,62,
Direct plus limited,Earlier,Known,10,1780,978,939,24,63,87,
Direct plus limited,Earlier,Known,15,1780,840,814,35,61,96,
Direct plus limited,Earlier,Known,20,1780,722,718,47,51,98,
Direct plus limited,Earlier,Known,25,1780,637,629,40,48,88,
Direct plus limited,Earlier,Known,30,1780,576,573,41,44,85,
Direct plus limited,Earlier,Known,35,1780,522,512,38,48,86,
Direct plus limited,Earlier,Known,40,1780,468,454,37,51,88,
Direct plus limited,Earlier,Known,45,1780,422,411,35,46,81,
Direct plus limited,Earlier,Known,50,1780,373,363,30,40,70,
Direct plus limited,Earlier,Known,55,1780,333,314,27,46,73,
Direct plus limited,Earlier,Known,60,1780,292,275,22,39,61,
Direct plus limited,Earlier,Known,65,1780,257,243,22,36,58,
Direct plus limited,Earlier,Known,70,1780,236,225,21,32,53,
Direct plus limited,Earlier,Known,75,1780,217,200,16,33,49,
Direct plus limited,Earlier,Known,80,1780,182,172,13,23,36,
Direct plus limited,Earlier,Known,85,1780,154,150,15,19,34,
Direct plus limited,Earlier,Known,90,1780,119,119,11,11,22,
Direct plus limited,Earlier,Known,95,1780,90,94,10,6,16,
Direct plus limited,Partial,All,5,574,452,413,2,41,43,22.0
Direct plus limited,Partial,All,10,574,426,380,4,50,54,35.0
Direct plus limited,Partial,All,15,574,401,348,6,59,65,40.0
Direct plus limited,Partial,All,20,574,367,329,14,52,66,45.0
Direct plus limited,Partial,All,25,574,350,307,9,52,61,45.0
Direct plus limited,Partial,All,30,574,325,283,14,56,70,49.0
Direct plus limited,Partial,All,35,574,302,265,15,52,67,53.0
Direct plus limited,Partial,All,40,574,286,244,13,55,68,49.0
Direct plus limited,Partial,All,45,574,263,220,9,52,61,47.0
Direct plus limited,Partial,All,50,574,247,200,5,52,57,45.0
Direct plus limited,Partial,All,55,574,228,180,6,54,60,44.0
Direct plus limited,Partial,All,60,574,204,170,8,42,50,41.0
Direct plus limited,Partial,All,65,574,192,152,4,44,48,37.0
Direct plus limited,Partial,All,70,574,160,127,7,40,47,32.0
Direct plus limited,Partial,All,75,574,125,113,14,26,40,25.0
Direct plus limited,Partial,All,80,574,100,95,11,16,27,14.0
Direct plus limited,Partial,All,85,574,82,76,9,15,24,11.0
Direct plus limited,Partial,All,90,574,56,62,11,5,16,7.0
Direct plus limited,Partial,All,95,574,32,34,8,6,14,7.0
Direct plus limited,Partial,Known,5,574,455,420,2,37,39,
Direct plus limited,Partial,Known,10,574,428,389,3,42,45,
Direct plus limited,Partial,Known,15,574,405,360,7,52,59,
Direct plus limited,Partial,Known,20,574,380,338,14,56,70,
Direct plus limited,Partial,Known,25,574,356,319,15,52,67,
Direct plus limited,Partial,Known,30,574,337,299,20,58,78,
Direct plus limited,Partial,Known,35,574,317,281,21,57,78,
Direct plus limited,Partial,Known,40,574,299,258,17,58,75,
Direct plus limited,Partial,Known,45,574,286,237,14,63,77,
Direct plus limited,Partial,Known,50,574,262,217,12,57,69,
Direct plus limited,Partial,Known,55,574,250,194,9,65,74,
Direct plus limited,Partial,Known,60,574,229,179,10,60,70,
Direct plus limited,Partial,Known,65,574,209,166,7,50,57,
Direct plus limited,Partial,Known,70,574,191,148,9,52,61,
Direct plus limited,Partial,Known,75,574,160,123,5,42,47,
Direct plus limited,Partial,Known,80,574,136,110,3,29,32,
Direct plus limited,Partial,Known,85,574,111,93,6,24,30,
Direct plus limited,Partial,Known,90,574,83,74,5,14,19,
Direct plus limited,Partial,Known,95,574,53,57,8,4,12,

## Shuffle.csv

File,Buyers,Budget,Observed,Mean,Low,Median,High,Upper tail
128-2021,267,54,2,0.6676676676676677,0.0,1.0,2.0,0.106
128-2022,261,53,1,1.5105105105105106,0.0,2.0,2.0,0.961
128-2023,258,52,3,2.022022022022022,1.0,2.0,3.0,0.229
128-2024,286,58,3,2.878878878878879,2.0,3.0,4.0,0.722
128-2025,195,39,0,0.0,0.0,0.0,0.0,1.0
128-2026,136,28,0,0.0,0.0,0.0,0.0,1.0
39-2021,29,6,4,1.974974974974975,0.0,2.0,4.0,0.03
39-2022,22,5,2,0.6746746746746747,0.0,1.0,2.0,0.078
39-2023,29,6,3,2.3703703703703702,1.0,2.0,4.0,0.445
39-2024,25,5,1,1.9039039039039038,1.0,2.0,3.0,0.977
39-2025,38,8,4,2.5265265265265264,1.0,3.0,4.0,0.141
39-2026,49,10,5,4.636636636636637,2.0,5.0,7.0,0.546
41-2021,29,6,0,0.0,0.0,0.0,0.0,1.0
41-2022,43,9,1,0.3733733733733734,0.0,0.0,1.0,0.36
41-2023,39,8,3,1.063063063063063,0.0,1.0,2.0,0.004
41-2024,64,13,2,1.4564564564564564,0.0,1.0,2.0,0.48
41-2025,195,39,3,3.780780780780781,2.0,4.0,5.0,0.972
41-2026,389,78,12,9.951951951951951,8.0,10.0,12.0,0.077
