BEGIN TRANSACTION;
CREATE TABLE "Block Performance" (
"setup" TEXT,
  "dataset" TEXT,
  "block" INTEGER,
  "model" TEXT,
  "n" INTEGER,
  "prevalence" REAL,
  "auc" REAL,
  "ap" REAL,
  "brier" REAL,
  "logloss" REAL,
  "mean_probability" REAL
);
INSERT INTO "Block Performance" VALUES('Primary','Synerise',2,'Activity',339499,0.11495763,0.66827932,0.27239863,0.0951187,0.33481344,0.08802782);
INSERT INTO "Block Performance" VALUES('Primary','Synerise',2,'Span',339499,0.11495763,0.66894485,0.27265858,0.09508339,0.33467346,0.08810696);
INSERT INTO "Block Performance" VALUES('Primary','Synerise',2,'Cadence',339499,0.11495763,0.66905894,0.27158676,0.09509847,0.33469949,0.08817011);
INSERT INTO "Block Performance" VALUES('Primary','UCI',5,'Activity',2334,0.27720651,0.68314797,0.51931368,0.17748653,0.5396089,0.29215018);
INSERT INTO "Block Performance" VALUES('Primary','UCI',6,'Activity',1016,0.2519685,0.69683131,0.51491131,0.16274721,0.50222766,0.25890768);
INSERT INTO "Block Performance" VALUES('Primary','UCI',7,'Activity',1411,0.3373494,0.67126118,0.57440027,0.2001212,0.58903223,0.28021535);
INSERT INTO "Block Performance" VALUES('Primary','UCI',8,'Activity',1466,0.26193724,0.7110085,0.52994819,0.16593018,0.50852853,0.27341321);
INSERT INTO "Block Performance" VALUES('Primary','UCI',9,'Activity',1720,0.26569767,0.66361915,0.46030304,0.17873772,0.54096419,0.26743887);
INSERT INTO "Block Performance" VALUES('Primary','UCI',5,'Span',2334,0.27720651,0.67553177,0.51444154,0.17857565,0.54282054,0.29063165);
INSERT INTO "Block Performance" VALUES('Primary','UCI',6,'Span',1016,0.2519685,0.68928608,0.49841431,0.16509122,0.50789424,0.25768111);
INSERT INTO "Block Performance" VALUES('Primary','UCI',7,'Span',1411,0.3373494,0.67309239,0.57548628,0.19967385,0.58761823,0.2796803);
INSERT INTO "Block Performance" VALUES('Primary','UCI',8,'Span',1466,0.26193724,0.70809987,0.53500298,0.16543405,0.50731754,0.27250568);
INSERT INTO "Block Performance" VALUES('Primary','UCI',9,'Span',1720,0.26569767,0.66660256,0.46258738,0.17829262,0.53991399,0.26845679);
INSERT INTO "Block Performance" VALUES('Primary','UCI',5,'Cadence',2334,0.27720651,0.67165542,0.50933161,0.1796146,0.54475342,0.29120738);
INSERT INTO "Block Performance" VALUES('Primary','UCI',6,'Cadence',1016,0.2519685,0.68557771,0.50472145,0.16465062,0.50680696,0.25748219);
INSERT INTO "Block Performance" VALUES('Primary','UCI',7,'Cadence',1411,0.3373494,0.67190491,0.56493951,0.2018082,0.59242854,0.28087375);
INSERT INTO "Block Performance" VALUES('Primary','UCI',8,'Cadence',1466,0.26193724,0.7156392,0.53958801,0.16468443,0.50509342,0.27228852);
INSERT INTO "Block Performance" VALUES('Primary','UCI',9,'Cadence',1720,0.26569767,0.66970899,0.45921814,0.17886457,0.54077741,0.26734238);
INSERT INTO "Block Performance" VALUES('Primary','UCI',5,'RFM activity',2334,0.27720651,0.68179798,0.53048785,0.176711,0.53904019,0.29397927);
INSERT INTO "Block Performance" VALUES('Primary','UCI',6,'RFM activity',1016,0.2519685,0.70295282,0.51007735,0.16334087,0.50173025,0.2605796);
INSERT INTO "Block Performance" VALUES('Primary','UCI',7,'RFM activity',1411,0.3373494,0.68644228,0.58954791,0.19754546,0.58393734,0.28042078);
INSERT INTO "Block Performance" VALUES('Primary','UCI',8,'RFM activity',1466,0.26193724,0.70907102,0.52530737,0.1662393,0.50876508,0.268826);
INSERT INTO "Block Performance" VALUES('Primary','UCI',9,'RFM activity',1720,0.26569767,0.66580993,0.46132411,0.17844185,0.54136797,0.26966054);
INSERT INTO "Block Performance" VALUES('Primary','UCI',5,'RFM cadence',2334,0.27720651,0.67796331,0.5168595,0.17886448,0.54393704,0.29430853);
INSERT INTO "Block Performance" VALUES('Primary','UCI',6,'RFM cadence',1016,0.2519685,0.69532535,0.50513635,0.16454504,0.50614325,0.260252);
INSERT INTO "Block Performance" VALUES('Primary','UCI',7,'RFM cadence',1411,0.3373494,0.68321238,0.57610767,0.19967455,0.58917527,0.28067872);
INSERT INTO "Block Performance" VALUES('Primary','UCI',8,'RFM cadence',1466,0.26193724,0.72067906,0.54554762,0.16294024,0.50106545,0.26940935);
INSERT INTO "Block Performance" VALUES('Primary','UCI',9,'RFM cadence',1720,0.26569767,0.67027206,0.46689628,0.17771822,0.54000814,0.27117658);
INSERT INTO "Block Performance" VALUES('Six-week baseline','Synerise',2,'Activity',262770,0.10826578,0.66692205,0.25918052,0.09045483,0.3208881,0.08685363);
INSERT INTO "Block Performance" VALUES('Six-week baseline','Synerise',2,'Span',262770,0.10826578,0.66765351,0.25941252,0.09044872,0.32084349,0.08686714);
INSERT INTO "Block Performance" VALUES('Six-week baseline','Synerise',2,'Cadence',262770,0.10826578,0.66779315,0.25906218,0.09045479,0.32085648,0.08690186);
INSERT INTO "Block Performance" VALUES('Six-week baseline','UCI',6,'Activity',1950,0.33897436,0.63124319,0.5301529,0.20907799,0.61438234,0.29367877);
INSERT INTO "Block Performance" VALUES('Six-week baseline','UCI',7,'Activity',800,0.30875,0.65848409,0.51874061,0.19546187,0.57927056,0.25782976);
INSERT INTO "Block Performance" VALUES('Six-week baseline','UCI',8,'Activity',1161,0.25753661,0.700601,0.53067684,0.16366228,0.50577938,0.2712306);
INSERT INTO "Block Performance" VALUES('Six-week baseline','UCI',9,'Activity',1193,0.30343671,0.68996616,0.5638207,0.18297924,0.54815481,0.27595314);
INSERT INTO "Block Performance" VALUES('Six-week baseline','UCI',10,'Activity',1184,0.31334459,0.63602908,0.50372327,0.19936702,0.58917481,0.27610144);
INSERT INTO "Block Performance" VALUES('Six-week baseline','UCI',11,'Activity',1484,0.27088949,0.67074517,0.47376611,0.18017116,0.54188285,0.27141754);
INSERT INTO "Block Performance" VALUES('Six-week baseline','UCI',6,'Span',1950,0.33897436,0.62899561,0.52841043,0.20953716,0.61537237,0.29303577);
INSERT INTO "Block Performance" VALUES('Six-week baseline','UCI',7,'Span',800,0.30875,0.65445747,0.51412717,0.19658733,0.5826697,0.25590099);
INSERT INTO "Block Performance" VALUES('Six-week baseline','UCI',8,'Span',1161,0.25753661,0.70380774,0.53786245,0.16241958,0.50290601,0.27184797);
INSERT INTO "Block Performance" VALUES('Six-week baseline','UCI',9,'Span',1193,0.30343671,0.68201628,0.5519476,0.18512244,0.55328922,0.27459507);
INSERT INTO "Block Performance" VALUES('Six-week baseline','UCI',10,'Span',1184,0.31334459,0.64068556,0.50697668,0.19876136,0.58743611,0.27627915);
INSERT INTO "Block Performance" VALUES('Six-week baseline','UCI',11,'Span',1484,0.27088949,0.6774894,0.47721422,0.17900873,0.53957471,0.27222237);
INSERT INTO "Block Performance" VALUES('Six-week baseline','UCI',6,'Cadence',1950,0.33897436,0.63250547,0.53040593,0.20864161,0.61277116,0.29199847);
INSERT INTO "Block Performance" VALUES('Six-week baseline','UCI',7,'Cadence',800,0.30875,0.65742252,0.52031881,0.1951621,0.57890094,0.25674026);
INSERT INTO "Block Performance" VALUES('Six-week baseline','UCI',8,'Cadence',1161,0.25753661,0.70614539,0.54838056,0.16095625,0.49887255,0.26949977);
INSERT INTO "Block Performance" VALUES('Six-week baseline','UCI',9,'Cadence',1193,0.30343671,0.68269276,0.55257246,0.18496776,0.55214091,0.27488693);
INSERT INTO "Block Performance" VALUES('Six-week baseline','UCI',10,'Cadence',1184,0.31334459,0.64552106,0.50892608,0.19834663,0.58664925,0.27640144);
INSERT INTO "Block Performance" VALUES('Six-week baseline','UCI',11,'Cadence',1484,0.27088949,0.67938726,0.47457177,0.17994577,0.54122615,0.27048838);
CREATE TABLE "Capacity Summary" (
"setup" TEXT,
  "dataset" TEXT,
  "from_model" TEXT,
  "to_model" TEXT,
  "coverage" REAL,
  "n" INTEGER,
  "selected" INTEGER,
  "base_returns" INTEGER,
  "cadence_returns" INTEGER,
  "common_selected" INTEGER,
  "changed_selected" INTEGER,
  "base_future_gross" REAL,
  "cadence_future_gross" REAL,
  "base_precision" REAL,
  "cadence_precision" REAL,
  "changed_share" REAL
);
INSERT INTO "Capacity Summary" VALUES('Primary','Synerise','Activity','Cadence',0.05,339499,16975,7063,7113,15718,1257,NULL,NULL,0.41608247,0.41902798,0.07405007);
INSERT INTO "Capacity Summary" VALUES('Primary','Synerise','Activity','Cadence',0.1,339499,33950,11203,11184,31168,2782,NULL,NULL,0.32998527,0.32942563,0.08194404);
INSERT INTO "Capacity Summary" VALUES('Primary','Synerise','Activity','Cadence',0.2,339499,67900,16800,16835,66707,1193,NULL,NULL,0.24742268,0.24793814,0.01756996);
INSERT INTO "Capacity Summary" VALUES('Primary','UCI','Activity','Cadence',0.05,7947,399,306,303,298,101,723923.74,619307.75,0.76691729,0.7593985,0.25313283);
INSERT INTO "Capacity Summary" VALUES('Primary','UCI','Activity','Cadence',0.1,7947,797,524,518,608,189,900963.95,906693.2,0.6574655,0.64993726,0.23713927);
INSERT INTO "Capacity Summary" VALUES('Primary','UCI','Activity','Cadence',0.2,7947,1592,865,849,1350,242,1188418.83,1200492.72,0.54334171,0.53329146,0.15201005);
INSERT INTO "Capacity Summary" VALUES('Primary','UCI','RFM activity','RFM cadence',0.05,7947,399,309,309,297,102,753924.9,682205.66,0.77443609,0.77443609,0.2556391);
INSERT INTO "Capacity Summary" VALUES('Primary','UCI','RFM activity','RFM cadence',0.1,7947,797,539,528,627,170,1028630.32,1006283.88,0.67628607,0.66248432,0.21329987);
INSERT INTO "Capacity Summary" VALUES('Primary','UCI','RFM activity','RFM cadence',0.2,7947,1592,856,868,1366,226,1248092.05,1256909.36,0.53768844,0.54522613,0.1419598);
INSERT INTO "Capacity Summary" VALUES('Six-week baseline','Synerise','Activity','Cadence',0.05,262770,13139,5208,5214,12161,978,NULL,NULL,0.3963772,0.39683385,0.07443489);
INSERT INTO "Capacity Summary" VALUES('Six-week baseline','Synerise','Activity','Cadence',0.1,262770,26277,8264,8282,24048,2229,NULL,NULL,0.31449557,0.31518058,0.08482704);
INSERT INTO "Capacity Summary" VALUES('Six-week baseline','Synerise','Activity','Cadence',0.2,262770,52554,12139,12159,51618,936,NULL,NULL,0.23098147,0.23136203,0.01781025);
INSERT INTO "Capacity Summary" VALUES('Six-week baseline','UCI','Activity','Cadence',0.05,7772,392,308,304,335,57,661370.84,620591.26,0.78571429,0.7755102,0.14540816);
INSERT INTO "Capacity Summary" VALUES('Six-week baseline','UCI','Activity','Cadence',0.1,7772,780,524,538,663,117,955774.48,943978.19,0.67179487,0.68974359,0.15);
INSERT INTO "Capacity Summary" VALUES('Six-week baseline','UCI','Activity','Cadence',0.2,7772,1556,857,853,1382,174,1252763.63,1262731.0,0.55077121,0.54820051,0.11182519);
CREATE TABLE "Cross Retailer Transfer" (
"train_site" TEXT,
  "test_site" TEXT,
  "model" TEXT,
  "n" INTEGER,
  "prevalence" REAL,
  "auc" REAL,
  "ap" REAL,
  "brier" REAL,
  "logloss" REAL,
  "mean_probability" REAL
);
INSERT INTO "Cross Retailer Transfer" VALUES('Synerise','UCI','Activity',7947,0.2793507,0.64632223,0.49039564,0.19093694,0.59397882,0.18680596);
INSERT INTO "Cross Retailer Transfer" VALUES('Synerise','UCI','Cadence',7947,0.2793507,0.64897778,0.49852493,0.18768162,0.57852962,0.19314353);
INSERT INTO "Cross Retailer Transfer" VALUES('UCI','Synerise','Activity',339499,0.11495763,0.62187811,0.2416404,0.10177417,0.35446378,0.17088399);
INSERT INTO "Cross Retailer Transfer" VALUES('UCI','Synerise','Cadence',339499,0.11495763,0.61890102,0.23124427,0.10297795,0.35720815,0.17105651);
CREATE TABLE "Frequency Segments" (
"dataset" TEXT,
  "freq_band" TEXT,
  "customers" INTEGER,
  "return_share" REAL,
  "future_days" REAL,
  "future_skus" REAL,
  "gross" REAL,
  "future_gross" REAL
);
INSERT INTO "Frequency Segments" VALUES('Synerise','1',284270,0.08495444,0.10250818,0.16403771,NULL,NULL);
INSERT INTO "Frequency Segments" VALUES('Synerise','2',38903,0.20903272,0.28195769,0.4873146,NULL,NULL);
INSERT INTO "Frequency Segments" VALUES('Synerise','3-5',14868,0.38619855,0.61198547,1.19444444,NULL,NULL);
INSERT INTO "Frequency Segments" VALUES('Synerise','6+',1458,0.68861454,1.67009602,3.85871056,NULL,NULL);
INSERT INTO "Frequency Segments" VALUES('UCI','1',5676,0.1969697,0.22251586,4.72093023,454.44324401,104.14435518);
INSERT INTO "Frequency Segments" VALUES('UCI','2',1424,0.37289326,0.45997191,9.14185393,908.80216292,271.93558989);
INSERT INTO "Frequency Segments" VALUES('UCI','3-5',727,0.62861073,0.97799175,17.74002751,2243.18285007,908.99148556);
INSERT INTO "Frequency Segments" VALUES('UCI','6+',120,0.95,3.30833333,74.49166667,7673.55983333,2961.228);
CREATE TABLE "Matched Descriptives" (
"dataset" TEXT,
  "freq_band" TEXT,
  "recency_band" TEXT,
  "cadence_band" TEXT,
  "n" INTEGER,
  "returns" INTEGER,
  "return_share" REAL,
  "future_days" REAL
);
INSERT INTO "Matched Descriptives" VALUES('Synerise','3','1-7','Higher regularity',821,323,0.39342266,0.60779537);
INSERT INTO "Matched Descriptives" VALUES('Synerise','3','1-7','Lower regularity',1850,714,0.38594595,0.59081081);
INSERT INTO "Matched Descriptives" VALUES('Synerise','3','8-14','Higher regularity',748,278,0.37165775,0.53475936);
INSERT INTO "Matched Descriptives" VALUES('Synerise','3','8-14','Lower regularity',1684,589,0.34976247,0.53147268);
INSERT INTO "Matched Descriptives" VALUES('Synerise','3','15-28','Higher regularity',921,304,0.330076,0.44733985);
INSERT INTO "Matched Descriptives" VALUES('Synerise','3','15-28','Lower regularity',2249,732,0.32547799,0.48599378);
INSERT INTO "Matched Descriptives" VALUES('Synerise','3','29-56','Higher regularity',546,134,0.24542125,0.35714286);
INSERT INTO "Matched Descriptives" VALUES('Synerise','3','29-56','Lower regularity',1051,260,0.24738344,0.34823977);
INSERT INTO "Matched Descriptives" VALUES('Synerise','4-5','1-7','Higher regularity',277,158,0.57039711,0.94584838);
INSERT INTO "Matched Descriptives" VALUES('Synerise','4-5','1-7','Lower regularity',1543,849,0.55022683,0.96241089);
INSERT INTO "Matched Descriptives" VALUES('Synerise','4-5','8-14','Higher regularity',197,94,0.47715736,0.77664975);
INSERT INTO "Matched Descriptives" VALUES('Synerise','4-5','8-14','Lower regularity',1190,590,0.49579832,0.87394958);
INSERT INTO "Matched Descriptives" VALUES('Synerise','4-5','15-28','Higher regularity',209,91,0.4354067,0.6507177);
INSERT INTO "Matched Descriptives" VALUES('Synerise','4-5','15-28','Lower regularity',1188,508,0.42760943,0.73821549);
INSERT INTO "Matched Descriptives" VALUES('Synerise','4-5','29-56','Higher regularity',76,23,0.30263158,0.42105263);
INSERT INTO "Matched Descriptives" VALUES('Synerise','4-5','29-56','Lower regularity',318,95,0.29874214,0.50628931);
INSERT INTO "Matched Descriptives" VALUES('Synerise','6-10','1-7','Higher regularity',34,26,0.76470588,1.55882353);
INSERT INTO "Matched Descriptives" VALUES('Synerise','6-10','1-7','Lower regularity',666,481,0.72222222,1.71471471);
INSERT INTO "Matched Descriptives" VALUES('Synerise','6-10','8-14','Higher regularity',26,18,0.69230769,1.96153846);
INSERT INTO "Matched Descriptives" VALUES('Synerise','6-10','8-14','Lower regularity',372,232,0.62365591,1.36021505);
INSERT INTO "Matched Descriptives" VALUES('Synerise','6-10','15-28','Higher regularity',16,13,0.8125,2.3125);
INSERT INTO "Matched Descriptives" VALUES('Synerise','6-10','15-28','Lower regularity',219,138,0.63013699,1.28310502);
INSERT INTO "Matched Descriptives" VALUES('Synerise','6-10','29-56','Higher regularity',3,1,0.33333333,0.33333333);
INSERT INTO "Matched Descriptives" VALUES('Synerise','6-10','29-56','Lower regularity',22,10,0.45454545,0.90909091);
INSERT INTO "Matched Descriptives" VALUES('Synerise','11+','1-7','Higher regularity',1,1,1.0,6.0);
INSERT INTO "Matched Descriptives" VALUES('Synerise','11+','1-7','Lower regularity',77,68,0.88311688,3.68831169);
INSERT INTO "Matched Descriptives" VALUES('Synerise','11+','8-14','Lower regularity',19,14,0.73684211,2.68421053);
INSERT INTO "Matched Descriptives" VALUES('Synerise','11+','15-28','Lower regularity',2,2,1.0,1.5);
INSERT INTO "Matched Descriptives" VALUES('Synerise','11+','29-56','Higher regularity',1,0,0.0,0.0);
INSERT INTO "Matched Descriptives" VALUES('UCI','3','1-7','Higher regularity',101,54,0.53465347,0.76237624);
INSERT INTO "Matched Descriptives" VALUES('UCI','3','1-7','Lower regularity',93,42,0.4516129,0.62365591);
INSERT INTO "Matched Descriptives" VALUES('UCI','3','8-14','Higher regularity',66,45,0.68181818,1.03030303);
INSERT INTO "Matched Descriptives" VALUES('UCI','3','8-14','Lower regularity',62,43,0.69354839,1.0);
INSERT INTO "Matched Descriptives" VALUES('UCI','3','15-28','Higher regularity',54,35,0.64814815,0.87037037);
INSERT INTO "Matched Descriptives" VALUES('UCI','3','15-28','Lower regularity',59,36,0.61016949,0.89830508);
INSERT INTO "Matched Descriptives" VALUES('UCI','3','29-56','Higher regularity',11,6,0.54545455,0.72727273);
INSERT INTO "Matched Descriptives" VALUES('UCI','3','29-56','Lower regularity',8,5,0.625,1.0);
INSERT INTO "Matched Descriptives" VALUES('UCI','4-5','1-7','Higher regularity',45,35,0.77777778,1.22222222);
INSERT INTO "Matched Descriptives" VALUES('UCI','4-5','1-7','Lower regularity',96,67,0.69791667,1.15625);
INSERT INTO "Matched Descriptives" VALUES('UCI','4-5','8-14','Higher regularity',24,19,0.79166667,1.41666667);
INSERT INTO "Matched Descriptives" VALUES('UCI','4-5','8-14','Lower regularity',58,39,0.67241379,1.10344828);
INSERT INTO "Matched Descriptives" VALUES('UCI','4-5','15-28','Higher regularity',12,5,0.41666667,0.91666667);
INSERT INTO "Matched Descriptives" VALUES('UCI','4-5','15-28','Lower regularity',32,21,0.65625,1.3125);
INSERT INTO "Matched Descriptives" VALUES('UCI','4-5','29-56','Higher regularity',2,2,1.0,1.5);
INSERT INTO "Matched Descriptives" VALUES('UCI','4-5','29-56','Lower regularity',4,3,0.75,2.5);
INSERT INTO "Matched Descriptives" VALUES('UCI','6-10','1-7','Higher regularity',18,18,1.0,2.72222222);
INSERT INTO "Matched Descriptives" VALUES('UCI','6-10','1-7','Lower regularity',55,51,0.92727273,2.30909091);
INSERT INTO "Matched Descriptives" VALUES('UCI','6-10','8-14','Higher regularity',4,4,1.0,3.0);
INSERT INTO "Matched Descriptives" VALUES('UCI','6-10','8-14','Lower regularity',10,10,1.0,2.8);
INSERT INTO "Matched Descriptives" VALUES('UCI','6-10','15-28','Higher regularity',2,1,0.5,1.0);
INSERT INTO "Matched Descriptives" VALUES('UCI','6-10','15-28','Lower regularity',2,1,0.5,1.0);
INSERT INTO "Matched Descriptives" VALUES('UCI','11+','1-7','Higher regularity',10,10,1.0,5.7);
INSERT INTO "Matched Descriptives" VALUES('UCI','11+','1-7','Lower regularity',18,18,1.0,6.44444444);
INSERT INTO "Matched Descriptives" VALUES('UCI','11+','8-14','Lower regularity',1,1,1.0,4.0);
CREATE TABLE "Matched Summary" (
"dataset" TEXT,
  "strata" INTEGER,
  "weighted_overlap_n" REAL,
  "weighted_return_difference" REAL,
  "positive_strata" INTEGER,
  "negative_strata" INTEGER
);
INSERT INTO "Matched Summary" VALUES('Synerise',9,3829.0,0.00808671,7,2);
INSERT INTO "Matched Summary" VALUES('UCI',4,254.0,0.04976416,3,1);
CREATE TABLE "Model Contrasts" (
"setup" TEXT,
  "dataset" TEXT,
  "algorithm" TEXT,
  "population" TEXT,
  "from_model" TEXT,
  "to_model" TEXT,
  "n" INTEGER,
  "customers" INTEGER,
  "auc_gain" REAL,
  "brier_reduction" REAL,
  "low" REAL,
  "high" REAL,
  "logloss_reduction" REAL
);
INSERT INTO "Model Contrasts" VALUES('Primary','Synerise','HGB','All','Activity','Span',339499,339499,0.00066553,3.531e-05,6.13e-06,6.45e-05,0.00013999);
INSERT INTO "Model Contrasts" VALUES('Primary','Synerise','HGB','Repeat','Activity','Span',55229,55229,0.00115829,0.00021094,3.26e-05,0.00038928,0.00075466);
INSERT INTO "Model Contrasts" VALUES('Primary','Synerise','HGB','At least three','Activity','Span',16326,16326,0.00077891,-5.07e-06,-0.00045448,0.00044433,4.957e-05);
INSERT INTO "Model Contrasts" VALUES('Primary','Synerise','HGB','All','Span','Cadence',339499,339499,0.00011409,-1.508e-05,-4.42e-05,1.404e-05,-2.603e-05);
INSERT INTO "Model Contrasts" VALUES('Primary','Synerise','HGB','Repeat','Span','Cadence',55229,55229,-0.00028046,-0.00010036,-0.00027817,7.745e-05,-0.00024747);
INSERT INTO "Model Contrasts" VALUES('Primary','Synerise','HGB','At least three','Span','Cadence',16326,16326,0.00011799,-5.837e-05,-0.00059921,0.00048247,-9.737e-05);
INSERT INTO "Model Contrasts" VALUES('Primary','Synerise','HGB','All','Activity','Cadence',339499,339499,0.00077962,2.023e-05,-1.779e-05,5.825e-05,0.00011395);
INSERT INTO "Model Contrasts" VALUES('Primary','Synerise','HGB','Repeat','Activity','Cadence',55229,55229,0.00087783,0.00011058,-0.00012153,0.0003427,0.00050719);
INSERT INTO "Model Contrasts" VALUES('Primary','Synerise','HGB','At least three','Activity','Cadence',16326,16326,0.0008969,-6.344e-05,-0.00069311,0.00056622,-4.78e-05);
INSERT INTO "Model Contrasts" VALUES('Primary','Synerise','Logistic','All','Activity','Span',339499,339499,1.055e-05,1.626e-05,5.36e-06,2.716e-05,6.564e-05);
INSERT INTO "Model Contrasts" VALUES('Primary','Synerise','Logistic','Repeat','Activity','Span',55229,55229,-0.00058132,0.00011291,4.614e-05,0.00017968,0.00032166);
INSERT INTO "Model Contrasts" VALUES('Primary','Synerise','Logistic','At least three','Activity','Span',16326,16326,0.00078902,0.00020535,3.864e-05,0.00037207,0.00051447);
INSERT INTO "Model Contrasts" VALUES('Primary','Synerise','Logistic','All','Span','Cadence',339499,339499,0.000195,2.591e-05,1.016e-05,4.167e-05,4.228e-05);
INSERT INTO "Model Contrasts" VALUES('Primary','Synerise','Logistic','Repeat','Span','Cadence',55229,55229,0.0005947,0.00023673,0.00014004,0.00033342,0.00076104);
INSERT INTO "Model Contrasts" VALUES('Primary','Synerise','Logistic','At least three','Span','Cadence',16326,16326,0.00123041,-0.00014064,-0.00040724,0.00012595,-0.00032653);
INSERT INTO "Model Contrasts" VALUES('Primary','Synerise','Logistic','All','Activity','Cadence',339499,339499,0.00020555,4.217e-05,2.433e-05,6.001e-05,0.00010792);
INSERT INTO "Model Contrasts" VALUES('Primary','Synerise','Logistic','Repeat','Activity','Cadence',55229,55229,1.338e-05,0.00034964,0.00024053,0.00045876,0.0010827);
INSERT INTO "Model Contrasts" VALUES('Primary','Synerise','Logistic','At least three','Activity','Cadence',16326,16326,0.00201943,6.471e-05,-0.00020909,0.00033851,0.00018794);
INSERT INTO "Model Contrasts" VALUES('Primary','UCI','HGB','All','Activity','Span',7947,3999,-0.00258653,-0.00035226,-0.00122949,0.00052497,-0.00096595);
INSERT INTO "Model Contrasts" VALUES('Primary','UCI','HGB','Repeat','Activity','Span',2271,1344,-0.00658147,-0.00183913,-0.00480316,0.0011249,-0.00457575);
INSERT INTO "Model Contrasts" VALUES('Primary','UCI','HGB','At least three','Activity','Span',847,491,-0.01245907,-0.00590028,-0.01098592,-0.00081464,-0.01268625);
INSERT INTO "Model Contrasts" VALUES('Primary','UCI','HGB','All','Span','Cadence',7947,3999,-9.0e-07,-0.00061327,-0.00143651,0.00020998,-0.00105934);
INSERT INTO "Model Contrasts" VALUES('Primary','UCI','HGB','Repeat','Span','Cadence',2271,1344,-0.00758323,-0.00243998,-0.00521691,0.00033694,-0.00519757);
INSERT INTO "Model Contrasts" VALUES('Primary','UCI','HGB','At least three','Span','Cadence',847,491,-0.01054913,-0.00386944,-0.00990814,0.00216926,-0.00883686);
INSERT INTO "Model Contrasts" VALUES('Primary','UCI','HGB','All','Activity','Cadence',7947,3999,-0.00258744,-0.00096553,-0.00212023,0.00018917,-0.00202529);
INSERT INTO "Model Contrasts" VALUES('Primary','UCI','HGB','Repeat','Activity','Cadence',2271,1344,-0.0141647,-0.00427911,-0.00814997,-0.00040825,-0.00977332);
INSERT INTO "Model Contrasts" VALUES('Primary','UCI','HGB','At least three','Activity','Cadence',847,491,-0.0230082,-0.00976972,-0.01722078,-0.00231867,-0.02152311);
INSERT INTO "Model Contrasts" VALUES('Primary','UCI','HGB','All','RFM activity','RFM cadence',7947,3999,0.00048773,-0.00039923,-0.0014993,0.00070083,-0.00121769);
INSERT INTO "Model Contrasts" VALUES('Primary','UCI','HGB','Repeat','RFM activity','RFM cadence',2271,1344,-0.0030402,-0.00170187,-0.00541826,0.00201452,-0.00468036);
INSERT INTO "Model Contrasts" VALUES('Primary','UCI','HGB','At least three','RFM activity','RFM cadence',847,491,-0.01316658,-0.00479446,-0.01203794,0.00244902,-0.01276735);
INSERT INTO "Model Contrasts" VALUES('Primary','UCI','Logistic','All','Activity','Span',7947,3999,8.711e-05,2.332e-05,-2.98e-06,4.962e-05,6.235e-05);
INSERT INTO "Model Contrasts" VALUES('Primary','UCI','Logistic','Repeat','Activity','Span',2271,1344,0.00069319,5.653e-05,-3.326e-05,0.00014632,0.00014717);
INSERT INTO "Model Contrasts" VALUES('Primary','UCI','Logistic','At least three','Activity','Span',847,491,-8.249e-05,4.015e-05,-9.611e-05,0.0001764,0.00013786);
INSERT INTO "Model Contrasts" VALUES('Primary','UCI','Logistic','All','Span','Cadence',7947,3999,-0.00041777,-3.51e-05,-0.00061087,0.00054066,-8.184e-05);
INSERT INTO "Model Contrasts" VALUES('Primary','UCI','Logistic','Repeat','Span','Cadence',2271,1344,0.00114187,-1.457e-05,-0.00203086,0.00200172,-1.51e-05);
INSERT INTO "Model Contrasts" VALUES('Primary','UCI','Logistic','At least three','Span','Cadence',847,491,-0.00617401,-0.00143575,-0.00612821,0.0032567,-0.00261438);
INSERT INTO "Model Contrasts" VALUES('Primary','UCI','Logistic','All','Activity','Cadence',7947,3999,-0.00033066,-1.178e-05,-0.00058872,0.00056516,-1.949e-05);
INSERT INTO "Model Contrasts" VALUES('Primary','UCI','Logistic','Repeat','Activity','Cadence',2271,1344,0.00183506,4.196e-05,-0.00197861,0.00206252,0.00013207);
INSERT INTO "Model Contrasts" VALUES('Primary','UCI','Logistic','At least three','Activity','Cadence',847,491,-0.0062565,-0.00139561,-0.00609877,0.00330755,-0.00247652);
INSERT INTO "Model Contrasts" VALUES('Primary','UCI','Logistic','All','RFM activity','RFM cadence',7947,3999,-0.00023502,5.753e-05,-0.00051815,0.00063321,0.00013793);
INSERT INTO "Model Contrasts" VALUES('Primary','UCI','Logistic','Repeat','RFM activity','RFM cadence',2271,1344,0.00436022,0.00028029,-0.00173637,0.00229695,0.00064054);
INSERT INTO "Model Contrasts" VALUES('Primary','UCI','Logistic','At least three','RFM activity','RFM cadence',847,491,-0.00550141,-0.00090921,-0.00558853,0.00377012,-0.001348);
INSERT INTO "Model Contrasts" VALUES('Six-week baseline','Synerise','HGB','All','Activity','Span',262770,262770,0.00073146,6.1e-06,-2.314e-05,3.534e-05,4.46e-05);
INSERT INTO "Model Contrasts" VALUES('Six-week baseline','Synerise','HGB','Repeat','Activity','Span',34573,34573,-0.00073937,-3.728e-05,-0.00025594,0.00018137,-5.383e-05);
INSERT INTO "Model Contrasts" VALUES('Six-week baseline','Synerise','HGB','At least three','Activity','Span',8654,8654,0.00036599,-0.00023929,-0.00083956,0.00036098,-0.00039264);
INSERT INTO "Model Contrasts" VALUES('Six-week baseline','Synerise','HGB','All','Span','Cadence',262770,262770,0.00013965,-6.07e-06,-3.308e-05,2.095e-05,-1.299e-05);
INSERT INTO "Model Contrasts" VALUES('Six-week baseline','Synerise','HGB','Repeat','Span','Cadence',34573,34573,-0.0004896,-3.163e-05,-0.00023519,0.00017194,-9.511e-05);
INSERT INTO "Model Contrasts" VALUES('Six-week baseline','Synerise','HGB','At least three','Span','Cadence',8654,8654,-0.00082731,1.3e-07,-0.00068139,0.00068165,6.89e-06);
INSERT INTO "Model Contrasts" VALUES('Six-week baseline','Synerise','HGB','All','Activity','Cadence',262770,262770,0.00087111,4.0e-08,-3.592e-05,3.599e-05,3.161e-05);
INSERT INTO "Model Contrasts" VALUES('Six-week baseline','Synerise','HGB','Repeat','Activity','Cadence',34573,34573,-0.00122897,-6.891e-05,-0.0003382,0.00020038,-0.00014894);
INSERT INTO "Model Contrasts" VALUES('Six-week baseline','Synerise','HGB','At least three','Activity','Cadence',8654,8654,-0.00046132,-0.00023916,-0.00104053,0.00056221,-0.00038575);
INSERT INTO "Model Contrasts" VALUES('Six-week baseline','UCI','HGB','All','Activity','Span',7772,3780,-0.00017028,-6.017e-05,-0.00079695,0.0006766,-0.00025159);
INSERT INTO "Model Contrasts" VALUES('Six-week baseline','UCI','HGB','Repeat','Activity','Span',1742,987,0.00197047,-0.00121755,-0.00429983,0.00186472,-0.00476347);
INSERT INTO "Model Contrasts" VALUES('Six-week baseline','UCI','HGB','At least three','Activity','Span',571,318,-0.00827262,-0.00259629,-0.00702421,0.00183163,-0.00738097);
INSERT INTO "Model Contrasts" VALUES('Six-week baseline','UCI','HGB','All','Span','Cadence',7772,3780,0.00328578,0.000498,-0.0002668,0.00126279,0.00162391);
INSERT INTO "Model Contrasts" VALUES('Six-week baseline','UCI','HGB','Repeat','Span','Cadence',1742,987,0.00421656,0.0006417,-0.00258739,0.0038708,0.00190107);
INSERT INTO "Model Contrasts" VALUES('Six-week baseline','UCI','HGB','At least three','Span','Cadence',571,318,0.00520479,-0.0013725,-0.00864745,0.00590244,-0.00248954);
INSERT INTO "Model Contrasts" VALUES('Six-week baseline','UCI','HGB','All','Activity','Cadence',7772,3780,0.0031155,0.00043783,-0.00053487,0.00141052,0.00137232);
INSERT INTO "Model Contrasts" VALUES('Six-week baseline','UCI','HGB','Repeat','Activity','Cadence',1742,987,0.00618703,-0.00057585,-0.00469687,0.00354517,-0.0028624);
INSERT INTO "Model Contrasts" VALUES('Six-week baseline','UCI','HGB','At least three','Activity','Cadence',571,318,-0.00306783,-0.00396879,-0.01146142,0.00352383,-0.0098705);
CREATE TABLE "Model Performance" (
"setup" TEXT,
  "dataset" TEXT,
  "algorithm" TEXT,
  "model" TEXT,
  "population" TEXT,
  "n_train" INTEGER,
  "n_test" INTEGER,
  "prevalence" REAL,
  "auc" REAL,
  "ap" REAL,
  "brier" REAL,
  "logloss" REAL,
  "mean_probability" REAL
);
INSERT INTO "Model Performance" VALUES('Primary','Synerise','HGB','Activity','All',321037,339499,0.11495763,0.66827932,0.27239863,0.0951187,0.33481344,0.08802782);
INSERT INTO "Model Performance" VALUES('Primary','Synerise','HGB','Activity','Repeat',321037,55229,0.26938746,0.65969,0.44264262,0.18403868,0.55394918,0.22223456);
INSERT INTO "Model Performance" VALUES('Primary','Synerise','HGB','Activity','At least three',321037,16326,0.41320593,0.64401281,0.56756943,0.228825,0.65020624,0.36387477);
INSERT INTO "Model Performance" VALUES('Primary','Synerise','HGB','Span','All',321037,339499,0.11495763,0.66894485,0.27265858,0.09508339,0.33467346,0.08810696);
INSERT INTO "Model Performance" VALUES('Primary','Synerise','HGB','Span','Repeat',321037,55229,0.26938746,0.66084829,0.44350309,0.18382774,0.55319452,0.22273908);
INSERT INTO "Model Performance" VALUES('Primary','Synerise','HGB','Span','At least three',321037,16326,0.41320593,0.64479172,0.56645452,0.22883007,0.65015667,0.36401295);
INSERT INTO "Model Performance" VALUES('Primary','Synerise','HGB','Cadence','All',321037,339499,0.11495763,0.66905894,0.27158676,0.09509847,0.33469949,0.08817011);
INSERT INTO "Model Performance" VALUES('Primary','Synerise','HGB','Cadence','Repeat',321037,55229,0.26938746,0.66056783,0.44238203,0.1839281,0.55344199,0.223112);
INSERT INTO "Model Performance" VALUES('Primary','Synerise','HGB','Cadence','At least three',321037,16326,0.41320593,0.6449097,0.56436284,0.22888844,0.65025404,0.36641509);
INSERT INTO "Model Performance" VALUES('Primary','Synerise','Logistic','Activity','All',321037,339499,0.11495763,0.66941288,0.27397849,0.09511858,0.3347993,0.08803692);
INSERT INTO "Model Performance" VALUES('Primary','Synerise','Logistic','Activity','Repeat',321037,55229,0.26938746,0.66005806,0.44481604,0.18396983,0.5536338,0.22199635);
INSERT INTO "Model Performance" VALUES('Primary','Synerise','Logistic','Activity','At least three',321037,16326,0.41320593,0.64566216,0.57050375,0.22789842,0.64793475,0.37194804);
INSERT INTO "Model Performance" VALUES('Primary','Synerise','Logistic','Span','All',321037,339499,0.11495763,0.66942342,0.27409445,0.09510232,0.33473366,0.08812762);
INSERT INTO "Model Performance" VALUES('Primary','Synerise','Logistic','Span','Repeat',321037,55229,0.26938746,0.65947674,0.44506243,0.18385692,0.55331214,0.22256904);
INSERT INTO "Model Performance" VALUES('Primary','Synerise','Logistic','Span','At least three',321037,16326,0.41320593,0.64645117,0.57135863,0.22769306,0.64742029,0.37087485);
INSERT INTO "Model Performance" VALUES('Primary','Synerise','Logistic','Cadence','All',321037,339499,0.11495763,0.66961842,0.27440198,0.09507641,0.33469138,0.08806693);
INSERT INTO "Model Performance" VALUES('Primary','Synerise','Logistic','Cadence','Repeat',321037,55229,0.26938746,0.66007144,0.44565997,0.18362019,0.5525511,0.22354745);
INSERT INTO "Model Performance" VALUES('Primary','Synerise','Logistic','Cadence','At least three',321037,16326,0.41320593,0.64768158,0.57198059,0.22783371,0.64774681,0.36694319);
INSERT INTO "Model Performance" VALUES('Primary','UCI','HGB','Activity','All',5699,7947,0.2793507,0.68322986,0.51535187,0.17775994,0.53816486,0.27697637);
INSERT INTO "Model Performance" VALUES('Primary','UCI','HGB','Activity','Repeat',5699,2271,0.48524879,0.66525751,0.68015392,0.22670775,0.64291495,0.47504372);
INSERT INTO "Model Performance" VALUES('Primary','UCI','HGB','Activity','At least three',5699,847,0.67414404,0.65310668,0.80704023,0.21016432,0.60238158,0.63763569);
INSERT INTO "Model Performance" VALUES('Primary','UCI','HGB','Span','All',5699,7947,0.2793507,0.68064333,0.51363634,0.1781122,0.53913081,0.27633147);
INSERT INTO "Model Performance" VALUES('Primary','UCI','HGB','Span','Repeat',5699,2271,0.48524879,0.65867604,0.67784779,0.22854688,0.6474907,0.47230317);
INSERT INTO "Model Performance" VALUES('Primary','UCI','HGB','Span','At least three',5699,847,0.67414404,0.64064761,0.80733354,0.2160646,0.61506783,0.61724804);
INSERT INTO "Model Performance" VALUES('Primary','UCI','HGB','Cadence','All',5699,7947,0.2793507,0.68064243,0.51043009,0.17872547,0.54019015,0.27640577);
INSERT INTO "Model Performance" VALUES('Primary','UCI','HGB','Cadence','Repeat',5699,2271,0.48524879,0.65109281,0.67133808,0.23098686,0.65268827,0.47403631);
INSERT INTO "Model Performance" VALUES('Primary','UCI','HGB','Cadence','At least three',5699,847,0.67414404,0.63009848,0.80043096,0.21993404,0.62390469,0.62432063);
INSERT INTO "Model Performance" VALUES('Primary','UCI','HGB','RFM activity','All',5699,7947,0.2793507,0.68611363,0.52064724,0.17714373,0.53716067,0.27739842);
INSERT INTO "Model Performance" VALUES('Primary','UCI','HGB','RFM activity','Repeat',5699,2271,0.48524879,0.67183587,0.68860777,0.22528396,0.64066123,0.47316486);
INSERT INTO "Model Performance" VALUES('Primary','UCI','HGB','RFM activity','At least three',5699,847,0.67414404,0.66087337,0.81288908,0.2099151,0.60202056,0.63392564);
INSERT INTO "Model Performance" VALUES('Primary','UCI','HGB','RFM cadence','All',5699,7947,0.2793507,0.68660136,0.51810113,0.17754297,0.53837836,0.27793477);
INSERT INTO "Model Performance" VALUES('Primary','UCI','HGB','RFM cadence','Repeat',5699,2271,0.48524879,0.66879567,0.68201503,0.22698582,0.6453416,0.47809348);
INSERT INTO "Model Performance" VALUES('Primary','UCI','HGB','RFM cadence','At least three',5699,847,0.67414404,0.64770679,0.80354145,0.21470957,0.61478791,0.63224012);
INSERT INTO "Model Performance" VALUES('Primary','UCI','Logistic','Activity','All',5699,7947,0.2793507,0.68715835,0.5270198,0.17568168,0.53266453,0.27089144);
INSERT INTO "Model Performance" VALUES('Primary','UCI','Logistic','Activity','Repeat',5699,2271,0.48524879,0.6878139,0.69862617,0.22131356,0.63040929,0.47325271);
INSERT INTO "Model Performance" VALUES('Primary','UCI','Logistic','Activity','At least three',5699,847,0.67414404,0.65999772,0.81532727,0.20469673,0.58951777,0.64454777);
INSERT INTO "Model Performance" VALUES('Primary','UCI','Logistic','Span','All',5699,7947,0.2793507,0.68724546,0.52710804,0.17565836,0.53260219,0.27101321);
INSERT INTO "Model Performance" VALUES('Primary','UCI','Logistic','Span','Repeat',5699,2271,0.48524879,0.68850709,0.69877229,0.22125703,0.63026212,0.47321289);
INSERT INTO "Model Performance" VALUES('Primary','UCI','Logistic','Span','At least three',5699,847,0.67414404,0.65991523,0.8151611,0.20465658,0.58937992,0.64527759);
INSERT INTO "Model Performance" VALUES('Primary','UCI','Logistic','Cadence','All',5699,7947,0.2793507,0.68682769,0.52621312,0.17569346,0.53268403,0.27254601);
INSERT INTO "Model Performance" VALUES('Primary','UCI','Logistic','Cadence','Repeat',5699,2271,0.48524879,0.68964896,0.69791495,0.2212716,0.63027722,0.47733294);
INSERT INTO "Model Performance" VALUES('Primary','UCI','Logistic','Cadence','At least three',5699,847,0.67414404,0.65374121,0.81130856,0.20609234,0.59199429,0.65110479);
INSERT INTO "Model Performance" VALUES('Primary','UCI','Logistic','RFM activity','All',5699,7947,0.2793507,0.69345986,0.53170225,0.17498052,0.53063914,0.27160271);
INSERT INTO "Model Performance" VALUES('Primary','UCI','Logistic','RFM activity','Repeat',5699,2271,0.48524879,0.68896353,0.70296349,0.22004276,0.6277276,0.4740743);
INSERT INTO "Model Performance" VALUES('Primary','UCI','Logistic','RFM activity','At least three',5699,847,0.67414404,0.67103226,0.82175968,0.2025733,0.58481311,0.64343983);
INSERT INTO "Model Performance" VALUES('Primary','UCI','Logistic','RFM cadence','All',5699,7947,0.2793507,0.69322484,0.5317532,0.17492299,0.53050121,0.27344618);
INSERT INTO "Model Performance" VALUES('Primary','UCI','Logistic','RFM cadence','Repeat',5699,2271,0.48524879,0.69332375,0.70426566,0.21976247,0.62708706,0.47805014);
INSERT INTO "Model Performance" VALUES('Primary','UCI','Logistic','RFM cadence','At least three',5699,847,0.67414404,0.66553085,0.81804559,0.20348251,0.58616111,0.65137055);
INSERT INTO "Model Performance" VALUES('Six-week baseline','Synerise','HGB','Activity','All',253625,262770,0.10826578,0.66692205,0.25918052,0.09045483,0.3208881,0.08685363);
INSERT INTO "Model Performance" VALUES('Six-week baseline','Synerise','HGB','Activity','Repeat',253625,34573,0.27579325,0.66060697,0.44565248,0.18773177,0.56158762,0.22207148);
INSERT INTO "Model Performance" VALUES('Six-week baseline','Synerise','HGB','Activity','At least three',253625,8654,0.4421077,0.63714172,0.58592469,0.23820391,0.67046097,0.36138841);
INSERT INTO "Model Performance" VALUES('Six-week baseline','Synerise','HGB','Span','All',253625,262770,0.10826578,0.66765351,0.25941252,0.09044872,0.32084349,0.08686714);
INSERT INTO "Model Performance" VALUES('Six-week baseline','Synerise','HGB','Span','Repeat',253625,34573,0.27579325,0.6598676,0.44553215,0.18776906,0.56164145,0.22208852);
INSERT INTO "Model Performance" VALUES('Six-week baseline','Synerise','HGB','Span','At least three',253625,8654,0.4421077,0.63750771,0.58567505,0.2384432,0.6708536,0.36069743);
INSERT INTO "Model Performance" VALUES('Six-week baseline','Synerise','HGB','Cadence','All',253625,262770,0.10826578,0.66779315,0.25906218,0.09045479,0.32085648,0.08690186);
INSERT INTO "Model Performance" VALUES('Six-week baseline','Synerise','HGB','Cadence','Repeat',253625,34573,0.27579325,0.659378,0.44461633,0.18780068,0.56173656,0.22269203);
INSERT INTO "Model Performance" VALUES('Six-week baseline','Synerise','HGB','Cadence','At least three',253625,8654,0.4421077,0.6366804,0.58307962,0.23844307,0.67084672,0.36356292);
INSERT INTO "Model Performance" VALUES('Six-week baseline','UCI','HGB','Activity','All',5864,7772,0.30133814,0.66018415,0.51795666,0.18988707,0.56669553,0.2769861);
INSERT INTO "Model Performance" VALUES('Six-week baseline','UCI','HGB','Activity','Repeat',5864,1742,0.54362801,0.66150107,0.72488893,0.23070332,0.6506352,0.50454418);
INSERT INTO "Model Performance" VALUES('Six-week baseline','UCI','HGB','Activity','At least three',5864,571,0.74605954,0.65396633,0.8579952,0.18247829,0.53959881,0.73048917);
INSERT INTO "Model Performance" VALUES('Six-week baseline','UCI','HGB','Span','All',5864,7772,0.30133814,0.66001387,0.51707081,0.18994724,0.56694712,0.27669075);
INSERT INTO "Model Performance" VALUES('Six-week baseline','UCI','HGB','Span','Repeat',5864,1742,0.54362801,0.66347154,0.72332891,0.23192087,0.65539867,0.50577319);
INSERT INTO "Model Performance" VALUES('Six-week baseline','UCI','HGB','Span','At least three',5864,571,0.74605954,0.6456937,0.85255616,0.18507458,0.54697977,0.72546474);
INSERT INTO "Model Performance" VALUES('Six-week baseline','UCI','HGB','Cadence','All',5864,7772,0.30133814,0.66329965,0.51970778,0.18944924,0.56532321,0.27589843);
INSERT INTO "Model Performance" VALUES('Six-week baseline','UCI','HGB','Cadence','Repeat',5864,1742,0.54362801,0.6676881,0.72648285,0.23127917,0.6534976,0.50056976);
INSERT INTO "Model Performance" VALUES('Six-week baseline','UCI','HGB','Cadence','At least three',5864,571,0.74605954,0.65089849,0.85604168,0.18644708,0.54946931,0.72277391);
CREATE TABLE "Original Index Bands" (
"sii_band" TEXT,
  "customers" INTEGER,
  "return_share" REAL,
  "mean_future_days" REAL,
  "mean_future_skus" REAL
);
INSERT INTO "Original Index Bands" VALUES('(-1.001, 0.0]',497347,0.11735669,0.16054988,0.24075545);
INSERT INTO "Original Index Bands" VALUES('(0.0, 0.1]',49559,0.24962166,0.40222765,0.65297928);
INSERT INTO "Original Index Bands" VALUES('(0.1, 0.3]',30160,0.30082891,0.49459549,0.80464191);
INSERT INTO "Original Index Bands" VALUES('(0.3, 0.6]',33362,0.50398657,1.14834243,2.14390624);
INSERT INTO "Original Index Bands" VALUES('(0.6, 1.0]',865,0.7132948,2.52254335,5.45317919);
CREATE TABLE "Original Split Audit" (
"baseline_customers" INTEGER,
  "return_share" REAL,
  "one_day_share" REAL,
  "sii_mean" REAL,
  "sii_median" REAL,
  "sii_upper_quartile" REAL,
  "sii_above_03" REAL,
  "sii_return_spearman" REAL,
  "sii_future_sku_spearman" REAL
);
INSERT INTO "Original Split Audit" VALUES(611293,0.15907593,0.81359839,0.03678966,0.0,0.0,0.05599115,0.25213548,0.26208764);
CREATE TABLE "Screening Policies" (
"setup" TEXT,
  "dataset" TEXT,
  "from_model" TEXT,
  "to_model" TEXT,
  "coverage" REAL,
  "n" INTEGER,
  "selected" INTEGER,
  "base_returns" INTEGER,
  "cadence_returns" INTEGER,
  "base_precision" REAL,
  "cadence_precision" REAL,
  "base_recall" REAL,
  "cadence_recall" REAL,
  "common_selected" INTEGER,
  "changed_selected" INTEGER
);
INSERT INTO "Screening Policies" VALUES('Primary','Synerise','Activity','Cadence',0.05,339499,16975,7063,7113,0.41608247,0.41902798,0.18097264,0.18225377,15718,1257);
INSERT INTO "Screening Policies" VALUES('Primary','Synerise','Activity','Cadence',0.1,339499,33950,11203,11184,0.32998527,0.32942563,0.28705032,0.28656349,31168,2782);
INSERT INTO "Screening Policies" VALUES('Primary','Synerise','Activity','Cadence',0.2,339499,67900,16800,16835,0.24742268,0.24793814,0.43046018,0.43135697,66707,1193);
INSERT INTO "Screening Policies" VALUES('Primary','UCI','Activity','Cadence',0.05,7947,398,308,304,0.77386935,0.7638191,0.13873874,0.13693694,295,103);
INSERT INTO "Screening Policies" VALUES('Primary','UCI','Activity','Cadence',0.1,7947,795,516,514,0.6490566,0.64654088,0.23243243,0.23153153,607,188);
INSERT INTO "Screening Policies" VALUES('Primary','UCI','Activity','Cadence',0.2,7947,1590,854,842,0.53710692,0.52955975,0.38468468,0.37927928,1353,237);
INSERT INTO "Screening Policies" VALUES('Primary','UCI','RFM activity','RFM cadence',0.05,7947,398,303,304,0.76130653,0.7638191,0.13648649,0.13693694,301,97);
INSERT INTO "Screening Policies" VALUES('Primary','UCI','RFM activity','RFM cadence',0.1,7947,795,529,526,0.66540881,0.66163522,0.23828829,0.23693694,615,180);
INSERT INTO "Screening Policies" VALUES('Primary','UCI','RFM activity','RFM cadence',0.2,7947,1590,859,874,0.54025157,0.54968553,0.38693694,0.39369369,1380,210);
INSERT INTO "Screening Policies" VALUES('Six-week baseline','Synerise','Activity','Cadence',0.05,262770,13139,5208,5214,0.3963772,0.39683385,0.18306443,0.18327533,12161,978);
INSERT INTO "Screening Policies" VALUES('Six-week baseline','Synerise','Activity','Cadence',0.1,262770,26277,8264,8282,0.31449557,0.31518058,0.29048473,0.29111744,24048,2229);
INSERT INTO "Screening Policies" VALUES('Six-week baseline','Synerise','Activity','Cadence',0.2,262770,52554,12139,12159,0.23098147,0.23136203,0.42669338,0.42739639,51618,936);
INSERT INTO "Screening Policies" VALUES('Six-week baseline','UCI','Activity','Cadence',0.05,7772,389,306,303,0.78663239,0.77892031,0.13065756,0.1293766,335,54);
INSERT INTO "Screening Policies" VALUES('Six-week baseline','UCI','Activity','Cadence',0.1,7772,778,528,529,0.67866324,0.67994859,0.22544833,0.22587532,645,133);
INSERT INTO "Screening Policies" VALUES('Six-week baseline','UCI','Activity','Cadence',0.2,7772,1555,858,861,0.55176849,0.55369775,0.36635354,0.3676345,1396,159);
CREATE TABLE "Source Audit" (
"dataset" TEXT,
  "raw_rows" INTEGER,
  "raw_customers" INTEGER,
  "clean_rows" INTEGER,
  "clean_customers" INTEGER,
  "distinct_raw_event_duplicates" REAL,
  "first" TEXT,
  "last" TEXT,
  "sku" INTEGER,
  "categories" REAL,
  "price_buckets" REAL,
  "unmatched_sku" REAL,
  "valid_positive_line_rows" REAL,
  "missing_customer_rows" REAL,
  "excluded_rows" REAL
);
INSERT INTO "Source Audit" VALUES('Synerise',2318502,909210,1866399,909210,380903.0,'2022-06-23 00:12:15','2022-12-08 00:09:15',639126,6337.0,100.0,0.0,NULL,NULL,NULL);
INSERT INTO "Source Audit" VALUES('UCI',1067371,5942,762173,5878,NULL,'2009-12-01 07:45:00','2011-12-09 12:50:00',4631,NULL,NULL,NULL,805549.0,243007.0,261822.0);
CREATE TABLE "Sources" (
"dataset" TEXT,
  "source" TEXT,
  "licence" TEXT,
  "official_documentation" TEXT,
  "download" TEXT,
  "files_used" TEXT,
  "measurement_limits" TEXT
);
INSERT INTO "Sources" VALUES('Synerise','Synerise dataset (RecSys Challenge 2025)','CC BY-NC 4.0','https://recsys.synerise.com/data-set','https://data.recsys.synerise.com/dataset/synerise_dataset.tar.gz','product_buy.parquet; product_properties.parquet','Price is bucket ID and purchases are events not orders');
INSERT INTO "Sources" VALUES('UCI','Chen (2012) Online Retail II','CC BY 4.0','https://doi.org/10.24432/C5CG6D','https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip','online_retail_II.xlsx (two worksheets)','Positive gross purchase amounts exclude cancellations and negative lines; no profit or net sales');
CREATE TABLE "Window Register" (
"dataset" TEXT,
  "block" INTEGER,
  "split" TEXT,
  "start" TEXT,
  "cutoff" TEXT,
  "end_exclusive" TEXT,
  "customers" INTEGER,
  "repeat_share" REAL,
  "three_share" REAL,
  "prevalence" REAL,
  "avg_freq" REAL,
  "avg_skus" REAL
);
INSERT INTO "Window Register" VALUES('Synerise',1,'Train','2022-06-24','2022-08-19','2022-09-09',321037,0.13363569,0.03343851,0.0804331,1.18927413,1.581718);
INSERT INTO "Window Register" VALUES('Synerise',2,'Test','2022-09-09','2022-11-04','2022-11-25',339499,0.16267795,0.04808851,0.11495763,1.24883137,1.78125709);
INSERT INTO "Window Register" VALUES('UCI',1,'Train','2009-12-02','2010-01-27','2010-02-17',1229,0.33197722,0.12286412,0.25386493,1.63628967,31.70138324);
INSERT INTO "Window Register" VALUES('UCI',2,'Train','2010-02-17','2010-04-14','2010-05-05',1462,0.250342,0.08413133,0.27633379,1.48221614,31.23119015);
INSERT INTO "Window Register" VALUES('UCI',3,'Train','2010-05-05','2010-06-30','2010-07-21',1582,0.27876106,0.10240202,0.26485461,1.52212389,31.35903919);
INSERT INTO "Window Register" VALUES('UCI',4,'Train','2010-07-21','2010-09-15','2010-10-06',1426,0.28471248,0.10238429,0.30785414,1.52244039,30.01683029);
INSERT INTO "Window Register" VALUES('UCI',5,'Test','2010-10-06','2010-12-01','2010-12-22',2334,0.34490146,0.13753213,0.27720651,1.66366752,37.11311054);
INSERT INTO "Window Register" VALUES('UCI',6,'Test','2010-12-22','2011-02-16','2011-03-09',1016,0.24409449,0.08366142,0.2519685,1.4261811,28.21948819);
INSERT INTO "Window Register" VALUES('UCI',7,'Test','2011-03-09','2011-05-04','2011-05-25',1411,0.24946846,0.08858965,0.3373494,1.46279235,28.41247342);
INSERT INTO "Window Register" VALUES('UCI',8,'Test','2011-05-25','2011-07-20','2011-08-10',1466,0.27148704,0.09549795,0.26193724,1.49249659,28.80354707);
INSERT INTO "Window Register" VALUES('UCI',9,'Test','2011-08-10','2011-10-05','2011-10-26',1720,0.27209302,0.10232558,0.26569767,1.48895349,33.11569767);
CREATE TABLE "Window Screening" (
"setup" TEXT,
  "dataset" TEXT,
  "block" INTEGER,
  "from_model" TEXT,
  "to_model" TEXT,
  "coverage" REAL,
  "n" INTEGER,
  "selected" INTEGER,
  "base_returns" INTEGER,
  "cadence_returns" INTEGER,
  "base_precision" REAL,
  "cadence_precision" REAL,
  "base_recall" REAL,
  "cadence_recall" REAL,
  "common_selected" INTEGER,
  "changed_selected" INTEGER,
  "base_future_gross" REAL,
  "cadence_future_gross" REAL
);
INSERT INTO "Window Screening" VALUES('Primary','Synerise',2,'Activity','Cadence',0.05,339499,16975,7063,7113,0.41608247,0.41902798,0.18097264,0.18225377,15718,1257,NULL,NULL);
INSERT INTO "Window Screening" VALUES('Primary','Synerise',2,'Activity','Cadence',0.1,339499,33950,11203,11184,0.32998527,0.32942563,0.28705032,0.28656349,31168,2782,NULL,NULL);
INSERT INTO "Window Screening" VALUES('Primary','Synerise',2,'Activity','Cadence',0.2,339499,67900,16800,16835,0.24742268,0.24793814,0.43046018,0.43135697,66707,1193,NULL,NULL);
INSERT INTO "Window Screening" VALUES('Primary','UCI',5,'Activity','Cadence',0.05,2334,117,88,87,0.75213675,0.74358974,0.13601236,0.13446677,92,25,264336.74,164795.99);
INSERT INTO "Window Screening" VALUES('Primary','UCI',6,'Activity','Cadence',0.05,1016,51,38,38,0.74509804,0.74509804,0.1484375,0.1484375,37,14,65711.81,57790.41);
INSERT INTO "Window Screening" VALUES('Primary','UCI',7,'Activity','Cadence',0.05,1411,71,63,57,0.88732394,0.8028169,0.13235294,0.1197479,53,18,116875.72,123060.14);
INSERT INTO "Window Screening" VALUES('Primary','UCI',8,'Activity','Cadence',0.05,1466,74,58,63,0.78378378,0.85135135,0.15104167,0.1640625,53,21,107497.1,101529.14);
INSERT INTO "Window Screening" VALUES('Primary','UCI',9,'Activity','Cadence',0.05,1720,86,59,58,0.68604651,0.6744186,0.12910284,0.12691466,63,23,169502.37,172132.07);
INSERT INTO "Window Screening" VALUES('Primary','UCI',5,'Activity','Cadence',0.1,2334,234,155,153,0.66239316,0.65384615,0.23956723,0.23647604,173,61,323632.65,331587.2);
INSERT INTO "Window Screening" VALUES('Primary','UCI',6,'Activity','Cadence',0.1,1016,102,67,66,0.65686275,0.64705882,0.26171875,0.2578125,80,22,78492.91,78308.91);
INSERT INTO "Window Screening" VALUES('Primary','UCI',7,'Activity','Cadence',0.1,1411,142,104,104,0.73239437,0.73239437,0.21848739,0.21848739,110,32,146768.46,170315.48);
INSERT INTO "Window Screening" VALUES('Primary','UCI',8,'Activity','Cadence',0.1,1466,147,97,92,0.65986395,0.62585034,0.25260417,0.23958333,116,31,140817.95,125398.48);
INSERT INTO "Window Screening" VALUES('Primary','UCI',9,'Activity','Cadence',0.1,1720,172,101,103,0.5872093,0.59883721,0.22100656,0.22538293,129,43,211251.98,201083.13);
INSERT INTO "Window Screening" VALUES('Primary','UCI',5,'Activity','Cadence',0.2,2334,467,257,253,0.5503212,0.54175589,0.39721793,0.39103555,394,73,455256.22,452575.88);
INSERT INTO "Window Screening" VALUES('Primary','UCI',6,'Activity','Cadence',0.2,1016,204,110,102,0.53921569,0.5,0.4296875,0.3984375,168,36,104798.82,100722.37);
INSERT INTO "Window Screening" VALUES('Primary','UCI',7,'Activity','Cadence',0.2,1411,283,177,172,0.6254417,0.60777385,0.37184874,0.36134454,241,42,193650.58,207881.66);
INSERT INTO "Window Screening" VALUES('Primary','UCI',8,'Activity','Cadence',0.2,1466,294,157,156,0.53401361,0.53061224,0.40885417,0.40625,247,47,182228.0,186219.66);
INSERT INTO "Window Screening" VALUES('Primary','UCI',9,'Activity','Cadence',0.2,1720,344,164,166,0.47674419,0.48255814,0.35886214,0.36323851,300,44,252485.21,253093.15);
INSERT INTO "Window Screening" VALUES('Primary','UCI',5,'RFM activity','RFM cadence',0.05,2334,117,93,90,0.79487179,0.76923077,0.14374034,0.13910355,90,27,277217.74,203292.01);
INSERT INTO "Window Screening" VALUES('Primary','UCI',6,'RFM activity','RFM cadence',0.05,1016,51,39,39,0.76470588,0.76470588,0.15234375,0.15234375,35,16,70626.87,68288.56);
INSERT INTO "Window Screening" VALUES('Primary','UCI',7,'RFM activity','RFM cadence',0.05,1411,71,62,61,0.87323944,0.85915493,0.1302521,0.12815126,55,16,117895.5,125871.26);
INSERT INTO "Window Screening" VALUES('Primary','UCI',8,'RFM activity','RFM cadence',0.05,1466,74,55,59,0.74324324,0.7972973,0.14322917,0.15364583,55,19,108006.62,107019.56);
INSERT INTO "Window Screening" VALUES('Primary','UCI',9,'RFM activity','RFM cadence',0.05,1720,86,60,60,0.69767442,0.69767442,0.13129103,0.13129103,62,24,180178.17,177734.27);
INSERT INTO "Window Screening" VALUES('Primary','UCI',5,'RFM activity','RFM cadence',0.1,2334,234,160,152,0.68376068,0.64957265,0.24729521,0.23493045,183,51,393623.11,365548.47);
INSERT INTO "Window Screening" VALUES('Primary','UCI',6,'RFM activity','RFM cadence',0.1,1016,102,65,64,0.6372549,0.62745098,0.25390625,0.25,82,20,83468.65,85224.55);
INSERT INTO "Window Screening" VALUES('Primary','UCI',7,'RFM activity','RFM cadence',0.1,1411,142,109,105,0.76760563,0.73943662,0.2289916,0.22058824,111,31,158863.78,176515.12);
INSERT INTO "Window Screening" VALUES('Primary','UCI',8,'RFM activity','RFM cadence',0.1,1466,147,101,103,0.68707483,0.70068027,0.26302083,0.26822917,117,30,160400.9,163270.78);
INSERT INTO "Window Screening" VALUES('Primary','UCI',9,'RFM activity','RFM cadence',0.1,1720,172,104,104,0.60465116,0.60465116,0.22757112,0.22757112,134,38,232273.88,215724.96);
INSERT INTO "Window Screening" VALUES('Primary','UCI',5,'RFM activity','RFM cadence',0.2,2334,467,260,252,0.55674518,0.53961456,0.40185471,0.38948995,387,80,477186.44,469191.89);
INSERT INTO "Window Screening" VALUES('Primary','UCI',6,'RFM activity','RFM cadence',0.2,1016,204,104,105,0.50980392,0.51470588,0.40625,0.41015625,177,27,106072.53,104378.42);
INSERT INTO "Window Screening" VALUES('Primary','UCI',7,'RFM activity','RFM cadence',0.2,1411,283,172,175,0.60777385,0.61837456,0.36134454,0.36764706,245,38,197061.99,215660.03);
INSERT INTO "Window Screening" VALUES('Primary','UCI',8,'RFM activity','RFM cadence',0.2,1466,294,153,162,0.52040816,0.55102041,0.3984375,0.421875,256,38,190227.33,192481.97);
INSERT INTO "Window Screening" VALUES('Primary','UCI',9,'RFM activity','RFM cadence',0.2,1720,344,167,174,0.48546512,0.50581395,0.3654267,0.38074398,301,43,277543.76,275197.05);
INSERT INTO "Window Screening" VALUES('Six-week baseline','Synerise',2,'Activity','Cadence',0.05,262770,13139,5208,5214,0.3963772,0.39683385,0.18306443,0.18327533,12161,978,NULL,NULL);
INSERT INTO "Window Screening" VALUES('Six-week baseline','Synerise',2,'Activity','Cadence',0.1,262770,26277,8264,8282,0.31449557,0.31518058,0.29048473,0.29111744,24048,2229,NULL,NULL);
INSERT INTO "Window Screening" VALUES('Six-week baseline','Synerise',2,'Activity','Cadence',0.2,262770,52554,12139,12159,0.23098147,0.23136203,0.42669338,0.42739639,51618,936,NULL,NULL);
INSERT INTO "Window Screening" VALUES('Six-week baseline','UCI',6,'Activity','Cadence',0.05,1950,98,76,76,0.7755102,0.7755102,0.11497731,0.11497731,81,17,260424.36,215208.89);
INSERT INTO "Window Screening" VALUES('Six-week baseline','UCI',7,'Activity','Cadence',0.05,800,40,31,32,0.775,0.8,0.12550607,0.12955466,33,7,35483.15,38127.84);
INSERT INTO "Window Screening" VALUES('Six-week baseline','UCI',8,'Activity','Cadence',0.05,1161,59,49,49,0.83050847,0.83050847,0.1638796,0.1638796,50,9,56701.99,60501.41);
INSERT INTO "Window Screening" VALUES('Six-week baseline','UCI',9,'Activity','Cadence',0.05,1193,60,53,54,0.88333333,0.9,0.14640884,0.14917127,51,9,79964.7,78860.16);
INSERT INTO "Window Screening" VALUES('Six-week baseline','UCI',10,'Activity','Cadence',0.05,1184,60,48,44,0.8,0.73333333,0.12938005,0.11859838,51,9,70865.29,67252.33);
INSERT INTO "Window Screening" VALUES('Six-week baseline','UCI',11,'Activity','Cadence',0.05,1484,75,51,49,0.68,0.65333333,0.12686567,0.12189055,69,6,157931.35,160640.63);
INSERT INTO "Window Screening" VALUES('Six-week baseline','UCI',6,'Activity','Cadence',0.1,1950,195,136,139,0.6974359,0.71282051,0.20574887,0.21028744,163,32,332136.23,358450.51);
INSERT INTO "Window Screening" VALUES('Six-week baseline','UCI',7,'Activity','Cadence',0.1,800,80,53,56,0.6625,0.7,0.2145749,0.22672065,71,9,56521.64,56373.7);
INSERT INTO "Window Screening" VALUES('Six-week baseline','UCI',8,'Activity','Cadence',0.1,1161,117,83,85,0.70940171,0.72649573,0.27759197,0.28428094,102,15,80565.93,89674.62);
INSERT INTO "Window Screening" VALUES('Six-week baseline','UCI',9,'Activity','Cadence',0.1,1193,120,85,86,0.70833333,0.71666667,0.23480663,0.23756906,103,17,162493.02,145035.34);
INSERT INTO "Window Screening" VALUES('Six-week baseline','UCI',10,'Activity','Cadence',0.1,1184,119,81,81,0.68067227,0.68067227,0.21832884,0.21832884,98,21,135622.18,101798.03);
INSERT INTO "Window Screening" VALUES('Six-week baseline','UCI',11,'Activity','Cadence',0.1,1484,149,86,91,0.57718121,0.61073826,0.21393035,0.22636816,126,23,188435.48,192645.99);
INSERT INTO "Window Screening" VALUES('Six-week baseline','UCI',6,'Activity','Cadence',0.2,1950,390,233,233,0.5974359,0.5974359,0.35249622,0.35249622,346,44,447119.12,450601.46);
INSERT INTO "Window Screening" VALUES('Six-week baseline','UCI',7,'Activity','Cadence',0.2,800,160,88,83,0.55,0.51875,0.3562753,0.33603239,145,15,84819.84,81294.96);
INSERT INTO "Window Screening" VALUES('Six-week baseline','UCI',8,'Activity','Cadence',0.2,1161,233,121,122,0.5193133,0.52360515,0.40468227,0.40802676,204,29,98811.97,109389.51);
INSERT INTO "Window Screening" VALUES('Six-week baseline','UCI',9,'Activity','Cadence',0.2,1193,239,142,140,0.59414226,0.58577406,0.39226519,0.38674033,209,30,195146.44,190861.81);
INSERT INTO "Window Screening" VALUES('Six-week baseline','UCI',10,'Activity','Cadence',0.2,1184,237,128,134,0.54008439,0.56540084,0.34501348,0.36118598,215,22,194846.54,200414.21);
INSERT INTO "Window Screening" VALUES('Six-week baseline','UCI',11,'Activity','Cadence',0.2,1484,297,145,141,0.48821549,0.47474747,0.36069652,0.35074627,263,34,232019.72,230169.05);
COMMIT;
