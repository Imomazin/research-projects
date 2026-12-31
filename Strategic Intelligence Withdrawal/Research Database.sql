BEGIN TRANSACTION;
CREATE TABLE "Advice Contrasts" (
"metric" TEXT,
  "ai_minus_human" REAL,
  "low" REAL,
  "high" REAL
);
INSERT INTO "Advice Contrasts" VALUES('initial_accuracy',-0.00294859,-0.01682702,0.01074469);
INSERT INTO "Advice Contrasts" VALUES('final_accuracy',0.00829229,-0.00374251,0.02040175);
INSERT INTO "Advice Contrasts" VALUES('advice_agreement',0.0339866,0.02012187,0.04817224);
INSERT INTO "Advice Contrasts" VALUES('benefit_per_record',0.02090729,0.00979412,0.03201176);
INSERT INTO "Advice Contrasts" VALUES('harm_per_record',0.00691104,0.00178371,0.01224243);
INSERT INTO "Advice Contrasts" VALUES('beneficial_acceptance',0.09072589,0.04934055,0.13088641);
INSERT INTO "Advice Contrasts" VALUES('harmful_acceptance',0.087134,0.0429489,0.13252488);
INSERT INTO "Advice Contrasts" VALUES('discrimination',0.00359189,-0.04092566,0.0486167);
INSERT INTO "Advice Contrasts" VALUES('standardised_initial_accuracy',-0.00466255,-0.01794983,0.00823023);
INSERT INTO "Advice Contrasts" VALUES('standardised_final_accuracy',0.00642662,-0.00562121,0.01832115);
INSERT INTO "Advice Contrasts" VALUES('standardised_advice_agreement',0.03309599,0.01962309,0.04696262);
INSERT INTO "Advice Contrasts" VALUES('standardised_benefit_per_record',0.01997964,0.00938121,0.03085095);
INSERT INTO "Advice Contrasts" VALUES('standardised_harm_per_record',0.00602239,0.00104526,0.0112126);
CREATE TABLE "Advice Summary" (
"group" TEXT,
  "metric" TEXT,
  "n_records" INTEGER,
  "n_participants" INTEGER,
  "estimate" REAL,
  "low" REAL,
  "high" REAL
);
INSERT INTO "Advice Summary" VALUES('human','initial_accuracy',17290,541,0.67773279,0.66753229,0.68772052);
INSERT INTO "Advice Summary" VALUES('human','final_accuracy',17290,541,0.73863505,0.73007784,0.74719589);
INSERT INTO "Advice Summary" VALUES('human','advice_agreement',17290,541,0.79543088,0.78504078,0.80563991);
INSERT INTO "Advice Summary" VALUES('human','benefit_per_record',17290,541,0.08999422,0.08228202,0.09785525);
INSERT INTO "Advice Summary" VALUES('human','harm_per_record',17290,541,0.03007519,0.02672362,0.03365154);
INSERT INTO "Advice Summary" VALUES('human','beneficial_acceptance',17290,541,0.45193146,0.42220117,0.48152696);
INSERT INTO "Advice Summary" VALUES('human','harmful_acceptance',17290,541,0.26449644,0.23630106,0.29399562);
INSERT INTO "Advice Summary" VALUES('human','discrimination',17290,541,0.18743502,0.15627565,0.21953101);
INSERT INTO "Advice Summary" VALUES('human','eligible_b_count',17290,541,3443.0,NULL,NULL);
INSERT INTO "Advice Summary" VALUES('human','eligible_h_count',17290,541,1966.0,NULL,NULL);
INSERT INTO "Advice Summary" VALUES('ai','initial_accuracy',17493,547,0.6747842,0.66519949,0.68432882);
INSERT INTO "Advice Summary" VALUES('ai','final_accuracy',17493,547,0.74692734,0.73796723,0.75520392);
INSERT INTO "Advice Summary" VALUES('ai','advice_agreement',17493,547,0.82941748,0.81996888,0.8389845);
INSERT INTO "Advice Summary" VALUES('ai','benefit_per_record',17493,547,0.1109015,0.10286233,0.11928543);
INSERT INTO "Advice Summary" VALUES('ai','harm_per_record',17493,547,0.03698622,0.03314195,0.04099034);
INSERT INTO "Advice Summary" VALUES('ai','beneficial_acceptance',17493,547,0.54265734,0.51405554,0.57271272);
INSERT INTO "Advice Summary" VALUES('ai','harmful_acceptance',17493,547,0.35163043,0.31866239,0.385584);
INSERT INTO "Advice Summary" VALUES('ai','discrimination',17493,547,0.19102691,0.15880255,0.22407607);
INSERT INTO "Advice Summary" VALUES('ai','eligible_b_count',17493,547,3575.0,NULL,NULL);
INSERT INTO "Advice Summary" VALUES('ai','eligible_h_count',17493,547,1840.0,NULL,NULL);
CREATE TABLE "Advice Tasks" (
"group" TEXT,
  "task" TEXT,
  "n" INTEGER,
  "eligible_b" INTEGER,
  "benefits" INTEGER,
  "eligible_h" INTEGER,
  "harms" INTEGER,
  "beneficial_acceptance" REAL,
  "harmful_acceptance" REAL
);
INSERT INTO "Advice Tasks" VALUES('human','art',8943,2046,947,1091,278,0.46285435,0.2548121);
INSERT INTO "Advice Tasks" VALUES('human','census',1565,183,86,119,46,0.46994536,0.38655462);
INSERT INTO "Advice Tasks" VALUES('human','cities',2015,311,151,323,91,0.48553055,0.28173375);
INSERT INTO "Advice Tasks" VALUES('human','sarcasm',4767,903,372,433,105,0.41196013,0.24249423);
INSERT INTO "Advice Tasks" VALUES('ai','art',8890,2092,1202,972,365,0.57456979,0.3755144);
INSERT INTO "Advice Tasks" VALUES('ai','census',1376,171,93,86,43,0.54385965,0.5);
INSERT INTO "Advice Tasks" VALUES('ai','cities',2528,464,286,335,125,0.61637931,0.37313433);
INSERT INTO "Advice Tasks" VALUES('ai','sarcasm',4699,848,359,447,114,0.42334906,0.25503356);
CREATE TABLE "Education Mean Contrasts" (
"arm" TEXT,
  "outcome" TEXT,
  "mean_difference" REAL,
  "low" REAL,
  "high" REAL
);
INSERT INTO "Education Mean Contrasts" VALUES('vanilla','Part2Tot',0.17858827,0.08871756,0.26543226);
INSERT INTO "Education Mean Contrasts" VALUES('vanilla','Part3Tot',-0.01010249,-0.102456,0.08810906);
INSERT INTO "Education Mean Contrasts" VALUES('augmented','Part2Tot',0.35828298,0.26534465,0.45129712);
INSERT INTO "Education Mean Contrasts" VALUES('augmented','Part3Tot',0.00318517,-0.0903782,0.09520908);
CREATE TABLE "Education Summary" (
"arm" TEXT,
  "n" INTEGER,
  "students" INTEGER,
  "classes" INTEGER,
  "teachers" INTEGER,
  "practice_mean" REAL,
  "exam_mean" REAL,
  "correlation" REAL,
  "corr_low" REAL,
  "corr_high" REAL,
  "practice_zero" REAL,
  "practice_one" REAL
);
INSERT INTO "Education Summary" VALUES('control',1170,349,19,13,0.31623932,0.34806632,0.64371905,0.56608735,0.70648668,0.34615385,0.05299145);
INSERT INTO "Education Summary" VALUES('vanilla',986,282,15,11,0.49482759,0.33796383,0.31596755,0.21838784,0.40973186,0.06693712,0.07200811);
INSERT INTO "Education Summary" VALUES('augmented',1099,312,16,11,0.67452229,0.3512515,0.25771699,0.17542017,0.32745145,0.05823476,0.32575068);
CREATE TABLE "Expert Descriptives" (
"n" INTEGER,
  "participants" INTEGER,
  "eligible_b" INTEGER,
  "benefits" INTEGER,
  "eligible_h" INTEGER,
  "harms" INTEGER
);
INSERT INTO "Expert Descriptives" VALUES(887,37,212,45,91,0);
CREATE TABLE "Fixed Requirement Frontier" (
"arm" TEXT,
  "gate" REAL,
  "exam_requirement" REAL,
  "n" INTEGER,
  "admitted" INTEGER,
  "mismatch" INTEGER,
  "missed_pass" INTEGER,
  "coverage" REAL,
  "conditional_mismatch" REAL,
  "false_admission_per_record" REAL
);
INSERT INTO "Fixed Requirement Frontier" VALUES('control',0.1,0.5,1170,765,422,22,0.65384615,0.55163399,0.36068376);
INSERT INTO "Fixed Requirement Frontier" VALUES('control',0.2,0.5,1170,765,422,22,0.65384615,0.55163399,0.36068376);
INSERT INTO "Fixed Requirement Frontier" VALUES('control',0.3,0.5,1170,519,222,68,0.44358974,0.42774566,0.18974359);
INSERT INTO "Fixed Requirement Frontier" VALUES('control',0.4,0.5,1170,519,222,68,0.44358974,0.42774566,0.18974359);
INSERT INTO "Fixed Requirement Frontier" VALUES('control',0.5,0.5,1170,364,124,125,0.31111111,0.34065934,0.10598291);
INSERT INTO "Fixed Requirement Frontier" VALUES('control',0.6,0.5,1170,289,87,163,0.24700855,0.30103806,0.07435897);
INSERT INTO "Fixed Requirement Frontier" VALUES('control',0.7,0.5,1170,173,34,226,0.14786325,0.19653179,0.02905983);
INSERT INTO "Fixed Requirement Frontier" VALUES('control',0.8,0.5,1170,134,28,259,0.11452991,0.20895522,0.02393162);
INSERT INTO "Fixed Requirement Frontier" VALUES('control',0.9,0.5,1170,62,9,312,0.05299145,0.14516129,0.00769231);
INSERT INTO "Fixed Requirement Frontier" VALUES('control',1.0,0.5,1170,62,9,312,0.05299145,0.14516129,0.00769231);
INSERT INTO "Fixed Requirement Frontier" VALUES('vanilla',0.1,0.5,986,920,630,5,0.93306288,0.68478261,0.63894523);
INSERT INTO "Fixed Requirement Frontier" VALUES('vanilla',0.2,0.5,986,920,630,5,0.93306288,0.68478261,0.63894523);
INSERT INTO "Fixed Requirement Frontier" VALUES('vanilla',0.3,0.5,986,748,490,37,0.75862069,0.65508021,0.4969574);
INSERT INTO "Fixed Requirement Frontier" VALUES('vanilla',0.4,0.5,986,748,490,37,0.75862069,0.65508021,0.4969574);
INSERT INTO "Fixed Requirement Frontier" VALUES('vanilla',0.5,0.5,986,512,302,85,0.51926978,0.58984375,0.30628803);
INSERT INTO "Fixed Requirement Frontier" VALUES('vanilla',0.6,0.5,986,432,248,111,0.43813387,0.57407407,0.2515213);
INSERT INTO "Fixed Requirement Frontier" VALUES('vanilla',0.7,0.5,986,232,120,183,0.23529412,0.51724138,0.12170385);
INSERT INTO "Fixed Requirement Frontier" VALUES('vanilla',0.8,0.5,986,167,82,210,0.1693712,0.49101796,0.0831643);
INSERT INTO "Fixed Requirement Frontier" VALUES('vanilla',0.9,0.5,986,71,31,255,0.07200811,0.43661972,0.03144016);
INSERT INTO "Fixed Requirement Frontier" VALUES('vanilla',1.0,0.5,986,71,31,255,0.07200811,0.43661972,0.03144016);
INSERT INTO "Fixed Requirement Frontier" VALUES('augmented',0.1,0.5,1099,1035,683,5,0.94176524,0.65990338,0.62147407);
INSERT INTO "Fixed Requirement Frontier" VALUES('augmented',0.2,0.5,1099,1035,683,5,0.94176524,0.65990338,0.62147407);
INSERT INTO "Fixed Requirement Frontier" VALUES('augmented',0.3,0.5,1099,921,588,24,0.83803458,0.63843648,0.53503185);
INSERT INTO "Fixed Requirement Frontier" VALUES('augmented',0.4,0.5,1099,921,588,24,0.83803458,0.63843648,0.53503185);
INSERT INTO "Fixed Requirement Frontier" VALUES('augmented',0.5,0.5,1099,814,508,51,0.74067334,0.62407862,0.4622384);
INSERT INTO "Fixed Requirement Frontier" VALUES('augmented',0.6,0.5,1099,763,476,70,0.69426752,0.62385321,0.43312102);
INSERT INTO "Fixed Requirement Frontier" VALUES('augmented',0.7,0.5,1099,609,367,115,0.55414013,0.60262726,0.33393995);
INSERT INTO "Fixed Requirement Frontier" VALUES('augmented',0.8,0.5,1099,538,330,149,0.48953594,0.6133829,0.30027298);
INSERT INTO "Fixed Requirement Frontier" VALUES('augmented',0.9,0.5,1099,358,205,204,0.32575068,0.5726257,0.18653321);
INSERT INTO "Fixed Requirement Frontier" VALUES('augmented',1.0,0.5,1099,358,205,204,0.32575068,0.5726257,0.18653321);
CREATE TABLE "Grouped Prediction" (
"arm" TEXT,
  "held_out" TEXT,
  "n" INTEGER,
  "groups" INTEGER,
  "r2_base" REAL,
  "r2_full" REAL,
  "r2_gain" REAL,
  "rmse_base" REAL,
  "rmse_full" REAL
);
INSERT INTO "Grouped Prediction" VALUES('control','Class',1156,19,0.32291947,0.49663887,0.1737194,0.23758741,0.20485336);
INSERT INTO "Grouped Prediction" VALUES('control','teacher',1156,13,0.3191749,0.49516242,0.17598751,0.23824349,0.20515358);
INSERT INTO "Grouped Prediction" VALUES('vanilla','Class',968,15,0.35666116,0.37233995,0.01567879,0.21017194,0.20759509);
INSERT INTO "Grouped Prediction" VALUES('vanilla','teacher',968,11,0.35215595,0.36750325,0.0153473,0.21090656,0.20839342);
INSERT INTO "Grouped Prediction" VALUES('augmented','Class',1077,16,0.34990194,0.37474527,0.02484333,0.23852272,0.23392078);
INSERT INTO "Grouped Prediction" VALUES('augmented','teacher',1077,11,0.34780493,0.37041145,0.02260652,0.23890711,0.23473007);
CREATE TABLE "Interior Scores" (
"arm" TEXT,
  "n" INTEGER,
  "correlation" REAL
);
INSERT INTO "Interior Scores" VALUES('control',703,0.4593779);
INSERT INTO "Interior Scores" VALUES('vanilla',849,0.20811517);
INSERT INTO "Interior Scores" VALUES('augmented',677,0.16753448);
CREATE TABLE "Notice Scenarios" (
"subset" TEXT,
  "lead_days" INTEGER,
  "identifier_shortfall" REAL,
  "provider_date_any_shortfall" REAL
);
INSERT INTO "Notice Scenarios" VALUES('All',30,0.00632911,0.03030303);
INSERT INTO "Notice Scenarios" VALUES('All',60,0.00632911,0.03030303);
INSERT INTO "Notice Scenarios" VALUES('All',90,0.12025316,0.33333333);
INSERT INTO "Notice Scenarios" VALUES('All',120,0.36708861,0.60606061);
INSERT INTO "Notice Scenarios" VALUES('All',180,0.39240506,0.66666667);
INSERT INTO "Notice Scenarios" VALUES('Anthropic',30,0.0,0.0);
INSERT INTO "Notice Scenarios" VALUES('Anthropic',60,0.0,0.0);
INSERT INTO "Notice Scenarios" VALUES('Anthropic',90,0.76190476,0.72727273);
INSERT INTO "Notice Scenarios" VALUES('Anthropic',120,0.80952381,0.81818182);
INSERT INTO "Notice Scenarios" VALUES('Anthropic',180,0.80952381,0.81818182);
INSERT INTO "Notice Scenarios" VALUES('OpenAI',30,0.00729927,0.04545455);
INSERT INTO "Notice Scenarios" VALUES('OpenAI',60,0.00729927,0.04545455);
INSERT INTO "Notice Scenarios" VALUES('OpenAI',90,0.02189781,0.13636364);
INSERT INTO "Notice Scenarios" VALUES('OpenAI',120,0.29927007,0.5);
INSERT INTO "Notice Scenarios" VALUES('OpenAI',180,0.32846715,0.59090909);
INSERT INTO "Notice Scenarios" VALUES('Past only',30,0.00869565,0.04);
INSERT INTO "Notice Scenarios" VALUES('Past only',60,0.00869565,0.04);
INSERT INTO "Notice Scenarios" VALUES('Past only',90,0.14782609,0.36);
INSERT INTO "Notice Scenarios" VALUES('Past only',120,0.34782609,0.6);
INSERT INTO "Notice Scenarios" VALUES('Past only',180,0.3826087,0.68);
CREATE TABLE "Notice Summary" (
"subset" TEXT,
  "unit" TEXT,
  "n" INTEGER,
  "median" REAL,
  "q1" REAL,
  "q3" REAL,
  "minimum" REAL,
  "under90" REAL
);
INSERT INTO "Notice Summary" VALUES('All','identifier',158,182.0,92.0,184.0,20.0,0.12025316);
INSERT INTO "Notice Summary" VALUES('All','provider-date median',33,114.0,76.0,183.0,20.0,0.33333333);
INSERT INTO "Notice Summary" VALUES('All','provider-date minimum',33,92.0,76.0,182.0,20.0,0.33333333);
INSERT INTO "Notice Summary" VALUES('Anthropic','identifier',21,63.0,62.0,76.0,60.0,0.76190476);
INSERT INTO "Notice Summary" VALUES('Anthropic','provider-date median',11,62.0,61.0,95.0,60.0,0.72727273);
INSERT INTO "Notice Summary" VALUES('Anthropic','provider-date minimum',11,62.0,61.0,95.0,60.0,0.72727273);
INSERT INTO "Notice Summary" VALUES('OpenAI','identifier',137,183.0,94.0,184.0,20.0,0.02189781);
INSERT INTO "Notice Summary" VALUES('OpenAI','provider-date median',22,180.5,92.0,184.0,20.0,0.13636364);
INSERT INTO "Notice Summary" VALUES('OpenAI','provider-date minimum',22,109.5,91.25,182.75,20.0,0.13636364);
INSERT INTO "Notice Summary" VALUES('Past only','identifier',115,182.0,92.0,184.0,20.0,0.14782609);
INSERT INTO "Notice Summary" VALUES('Past only','provider-date median',25,114.0,63.0,183.0,20.0,0.36);
INSERT INTO "Notice Summary" VALUES('Past only','provider-date minimum',25,92.0,63.0,181.0,20.0,0.36);
CREATE TABLE "Provider Notices" (
"provider" TEXT,
  "model_id" TEXT,
  "notice_date" TEXT,
  "retirement_date" TEXT,
  "source_line" INTEGER,
  "source_url" TEXT,
  "status_as_of_cutoff" TEXT
);
INSERT INTO "Provider Notices" VALUES('OpenAI','tts-1','2026-10-01','2027-01-06',41,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','tts-1-hd','2026-10-01','2027-01-06',42,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4o-mini-tts','2026-10-01','2027-01-06',43,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4o-mini-tts-2025-03-20','2026-10-01','2027-01-06',43,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4o-mini-tts-2025-12-15','2026-10-01','2027-01-06',43,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4o','2026-10-14','2027-01-14',44,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4o-2024-08-06','2026-10-14','2027-01-14',44,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4o-2024-11-20','2026-10-14','2027-01-14',44,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4o-mini','2026-10-14','2027-01-14',45,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4o-mini-2024-07-18','2026-10-14','2027-01-14',45,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4.1','2026-10-14','2027-01-14',46,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4.1-2025-04-14','2026-10-14','2027-01-14',46,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4.1-mini','2026-10-14','2027-01-14',47,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4.1-mini-2025-04-14','2026-10-14','2027-01-14',47,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-realtime','2026-07-20','2027-01-20',48,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-realtime-2025-08-28','2026-07-20','2027-01-20',48,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-audio','2026-07-20','2027-01-20',49,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-audio-2025-08-28','2026-07-20','2027-01-20',49,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4o-audio','2026-07-20','2027-01-20',50,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4o-realtime','2026-07-20','2027-01-20',51,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-realtime-mini','2026-07-20','2027-01-20',52,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-realtime-mini-2025-12-15','2026-07-20','2027-01-20',52,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-audio-mini','2026-07-20','2027-01-20',53,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-audio-mini-2025-12-15','2026-07-20','2027-01-20',53,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4o-mini-realtime','2026-07-20','2027-01-20',54,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4o-mini-audio','2026-07-20','2027-01-20',55,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4o-mini-transcribe-2025-03-20','2026-07-20','2027-01-20',56,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-5.5-cyber-preview','2026-11-05','2027-02-01',57,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-image-2','2026-11-10','2027-02-10',58,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-image-2-2026-04-21','2026-11-10','2027-02-10',58,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','whisper-1','2026-08-26','2027-02-26',59,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4o-transcribe','2026-08-26','2027-02-26',60,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4o-mini-transcribe','2026-08-26','2027-02-26',61,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4o-mini-transcribe-2025-12-15','2026-08-26','2027-02-26',61,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4o-transcribe-diarize','2026-08-26','2027-02-26',62,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-5.3-codex','2026-10-01','2027-04-01',63,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-5.4-nano','2026-10-01','2027-04-01',64,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-5.4-nano-2026-03-17','2026-10-01','2027-04-01',64,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-5.1','2026-10-01','2027-04-01',65,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-5.1-2025-11-13','2026-10-01','2027-04-01',65,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-realtime-2','2026-12-01','2027-06-01',66,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-live-1','2026-12-01','2027-06-01',67,'https://developers.openai.com/api/docs/deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-5','2026-06-11','2026-12-11',130,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-5-2025-08-07','2026-06-11','2026-12-11',130,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-5-mini','2026-06-11','2026-12-11',131,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-5-mini-2025-08-07','2026-06-11','2026-12-11',131,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-5-nano','2026-06-11','2026-12-11',132,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-5-nano-2025-08-07','2026-06-11','2026-12-11',132,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-5-pro','2026-06-11','2026-12-11',133,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-5-pro-2025-10-06','2026-06-11','2026-12-11',133,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','o3','2026-06-11','2026-12-11',134,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','o3-2025-04-16','2026-06-11','2026-12-11',134,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','o3-pro','2026-06-11','2026-12-11',135,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','o3-pro-2025-06-10','2026-06-11','2026-12-11',135,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-image-1-mini','2026-06-02','2026-12-01',136,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-image-1.5','2026-06-02','2026-12-01',137,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-image-1.5-2025-12-16','2026-06-02','2026-12-01',137,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','chatgpt-image-latest','2026-06-02','2026-12-01',138,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-3.5-turbo-0125','2026-04-22','2026-10-23',142,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-3.5-turbo','2026-04-22','2026-10-23',142,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-3.5-turbo-completions','2026-04-22','2026-10-23',142,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4-0613','2026-04-22','2026-10-23',143,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4','2026-04-22','2026-10-23',143,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4-0613-completions','2026-04-22','2026-10-23',143,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4-completions','2026-04-22','2026-10-23',143,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4-1106-preview','2026-04-22','2026-10-23',144,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4-turbo','2026-04-22','2026-10-23',145,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4-turbo-2024-04-09','2026-04-22','2026-10-23',145,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4-turbo-completions','2026-04-22','2026-10-23',145,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4.1-nano','2026-04-22','2026-10-23',146,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4.1-nano-2025-04-14','2026-04-22','2026-10-23',146,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4o-2024-05-13','2026-04-22','2026-10-23',147,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-image-1','2026-04-22','2026-10-23',148,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','o1-2024-12-17','2026-04-22','2026-10-23',149,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','o1','2026-04-22','2026-10-23',149,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','o1-pro-2025-03-19','2026-04-22','2026-10-23',150,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','o1-pro','2026-04-22','2026-10-23',150,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','o3-mini-2025-01-31','2026-04-22','2026-10-23',151,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','o3-mini','2026-04-22','2026-10-23',151,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','ft-o4-mini-2025-04-16','2026-04-22','2026-10-23',152,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','o4-mini-2025-04-16','2026-04-22','2026-10-23',153,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','o4-mini','2026-04-22','2026-10-23',153,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-5.4-cyber','2026-09-11','2026-10-01',154,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-3.5-turbo-instruct','2025-09-26','2026-09-28',155,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','babbage-002','2025-09-26','2026-09-28',156,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','davinci-002','2025-09-26','2026-09-28',157,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-3.5-turbo-1106','2025-09-26','2026-09-28',158,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','sora-2','2026-03-24','2026-09-24',160,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','sora-2-pro','2026-03-24','2026-09-24',161,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','sora-2-2025-10-06','2026-03-24','2026-09-24',162,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','sora-2-2025-12-08','2026-03-24','2026-09-24',163,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','sora-2-pro-2025-10-06','2026-03-24','2026-09-24',164,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-5.2-chat-latest','2026-05-08','2026-08-10',166,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-5.3-chat-latest','2026-05-08','2026-08-10',167,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','computer-use-preview-2025-03-11','2026-04-22','2026-07-23',168,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','computer-use-preview','2026-04-22','2026-07-23',168,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4o-mini-search-preview-2025-03-11','2026-04-22','2026-07-23',169,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4o-search-preview-2025-03-11','2026-04-22','2026-07-23',170,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-5-chat-latest','2026-04-22','2026-07-23',171,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-5-codex','2026-04-22','2026-07-23',172,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-5.1-chat-latest','2026-04-22','2026-07-23',173,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-5.1-codex','2026-04-22','2026-07-23',174,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-5.1-codex-max','2026-04-22','2026-07-23',175,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-5.1-codex-mini','2026-04-22','2026-07-23',176,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-audio-mini-2025-10-06','2026-04-22','2026-07-23',177,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-realtime-mini-2025-10-06','2026-04-22','2026-07-23',178,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','o3-deep-research-2025-06-26','2026-04-22','2026-07-23',179,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','o3-deep-research','2026-04-22','2026-07-23',179,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','o4-mini-deep-research-2025-06-26','2026-04-22','2026-07-23',180,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','o4-mini-deep-research','2026-04-22','2026-07-23',180,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-5.2-codex','2026-04-22','2026-07-23',181,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','dall-e-2','2025-11-14','2026-05-12',182,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','dall-e-3','2025-11-14','2026-05-12',183,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4o-realtime-preview','2025-09-15','2026-05-07',185,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4o-realtime-preview-2025-06-03','2025-09-15','2026-05-07',186,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4o-realtime-preview-2024-12-17','2025-09-15','2026-05-07',187,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4o-mini-realtime-preview','2025-09-15','2026-05-07',188,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4o-audio-preview','2025-09-15','2026-05-07',189,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4o-mini-audio-preview','2025-09-15','2026-05-07',190,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4-0314','2025-09-26','2026-03-26',191,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4-0125-preview','2025-09-26','2026-03-26',192,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4-turbo-preview','2025-09-26','2026-03-26',192,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4-turbo-preview-completions','2025-09-26','2026-03-26',192,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','chatgpt-4o-latest','2025-11-18','2026-02-17',193,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','codex-mini-latest','2025-11-17','2026-02-12',194,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','text-moderation-007','2025-04-28','2025-10-27',195,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','text-moderation-stable','2025-04-28','2025-10-27',196,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','text-moderation-latest','2025-04-28','2025-10-27',197,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','o1-mini','2025-04-28','2025-10-27',198,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4o-realtime-preview-2024-10-01','2025-06-10','2025-10-10',199,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4o-audio-preview-2024-10-01','2025-06-10','2025-10-10',200,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','o1-preview','2025-04-28','2025-07-28',201,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4.5-preview','2025-04-14','2025-07-14',202,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4-32k','2024-06-06','2025-06-06',203,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4-32k-0613','2024-06-06','2025-06-06',204,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4-vision-preview','2024-06-06','2024-12-06',207,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('OpenAI','gpt-4-1106-vision-preview','2024-06-06','2024-12-06',208,'https://developers.openai.com/api/docs/deprecations','past');
INSERT INTO "Provider Notices" VALUES('Anthropic','claude-opus-4-5-20251101','2026-11-23','2027-01-22',245,'https://platform.claude.com/docs/en/about-claude/model-deprecations','upcoming');
INSERT INTO "Provider Notices" VALUES('Anthropic','claude-sonnet-4-5-20250929','2026-09-30','2026-11-30',261,'https://platform.claude.com/docs/en/about-claude/model-deprecations','past');
INSERT INTO "Provider Notices" VALUES('Anthropic','claude-opus-4-1-20250805','2026-06-05','2026-08-05',277,'https://platform.claude.com/docs/en/about-claude/model-deprecations','past');
INSERT INTO "Provider Notices" VALUES('Anthropic','claude-sonnet-4-20250514','2026-04-14','2026-06-15',288,'https://platform.claude.com/docs/en/about-claude/model-deprecations','past');
INSERT INTO "Provider Notices" VALUES('Anthropic','claude-opus-4-20250514','2026-04-14','2026-06-15',289,'https://platform.claude.com/docs/en/about-claude/model-deprecations','past');
INSERT INTO "Provider Notices" VALUES('Anthropic','claude-3-haiku-20240307','2026-02-19','2026-04-20',300,'https://platform.claude.com/docs/en/about-claude/model-deprecations','past');
INSERT INTO "Provider Notices" VALUES('Anthropic','claude-3-5-haiku-20241022','2025-12-19','2026-02-19',311,'https://platform.claude.com/docs/en/about-claude/model-deprecations','past');
INSERT INTO "Provider Notices" VALUES('Anthropic','claude-3-7-sonnet-20250219','2025-10-28','2026-02-19',322,'https://platform.claude.com/docs/en/about-claude/model-deprecations','past');
INSERT INTO "Provider Notices" VALUES('Anthropic','claude-3-5-sonnet-20240620','2025-08-13','2025-10-28',333,'https://platform.claude.com/docs/en/about-claude/model-deprecations','past');
INSERT INTO "Provider Notices" VALUES('Anthropic','claude-3-5-sonnet-20241022','2025-08-13','2025-10-28',334,'https://platform.claude.com/docs/en/about-claude/model-deprecations','past');
INSERT INTO "Provider Notices" VALUES('Anthropic','claude-3-opus-20240229','2025-06-30','2026-01-05',345,'https://platform.claude.com/docs/en/about-claude/model-deprecations','past');
INSERT INTO "Provider Notices" VALUES('Anthropic','claude-2.0','2025-01-21','2025-07-21',356,'https://platform.claude.com/docs/en/about-claude/model-deprecations','past');
INSERT INTO "Provider Notices" VALUES('Anthropic','claude-2.1','2025-01-21','2025-07-21',357,'https://platform.claude.com/docs/en/about-claude/model-deprecations','past');
INSERT INTO "Provider Notices" VALUES('Anthropic','claude-3-sonnet-20240229','2025-01-21','2025-07-21',358,'https://platform.claude.com/docs/en/about-claude/model-deprecations','past');
INSERT INTO "Provider Notices" VALUES('Anthropic','claude-1.0','2024-09-04','2024-11-06',368,'https://platform.claude.com/docs/en/about-claude/model-deprecations','past');
INSERT INTO "Provider Notices" VALUES('Anthropic','claude-1.1','2024-09-04','2024-11-06',369,'https://platform.claude.com/docs/en/about-claude/model-deprecations','past');
INSERT INTO "Provider Notices" VALUES('Anthropic','claude-1.2','2024-09-04','2024-11-06',370,'https://platform.claude.com/docs/en/about-claude/model-deprecations','past');
INSERT INTO "Provider Notices" VALUES('Anthropic','claude-1.3','2024-09-04','2024-11-06',371,'https://platform.claude.com/docs/en/about-claude/model-deprecations','past');
INSERT INTO "Provider Notices" VALUES('Anthropic','claude-instant-1.0','2024-09-04','2024-11-06',372,'https://platform.claude.com/docs/en/about-claude/model-deprecations','past');
INSERT INTO "Provider Notices" VALUES('Anthropic','claude-instant-1.1','2024-09-04','2024-11-06',373,'https://platform.claude.com/docs/en/about-claude/model-deprecations','past');
INSERT INTO "Provider Notices" VALUES('Anthropic','claude-instant-1.2','2024-09-04','2024-11-06',374,'https://platform.claude.com/docs/en/about-claude/model-deprecations','past');
CREATE TABLE "Sources" (
"evidence" TEXT,
  "source" TEXT,
  "location" TEXT,
  "version_or_date" TEXT,
  "unit" TEXT,
  "access" TEXT
);
INSERT INTO "Sources" VALUES('education','Bastani et al. (2025) PNAS','https://github.com/obastani/GenAICanHarmLearning/blob/main/main_regressions/final_data.csv','b6b9babbfafc2fe5f140498cb1ed96ea00890919','student session','upstream only');
INSERT INTO "Sources" VALUES('advice','Vodrahalli et al. (2022) AIES','https://github.com/kailas-v/human-ai-interactions/blob/main/haiid_dataset.csv','320e0f9be42bab5e2688d2dec89ae65bc4db06bb','advice interaction','upstream only');
INSERT INTO "Sources" VALUES('notice','OpenAI API deprecations','https://developers.openai.com/api/docs/deprecations','2026-12-31','model identifier','transcribed dates');
INSERT INTO "Sources" VALUES('notice','Anthropic model deprecations','https://platform.claude.com/docs/en/about-claude/model-deprecations','2026-12-31','model identifier','transcribed dates');
INSERT INTO "Sources" VALUES('strategic','Doshi et al. (2025) SMJ','https://doi.org/10.1002/smj.3677','Tables 3 and 4','configuration summary','transcribed numeric facts');
CREATE TABLE "Strategic Configurations" (
"study" INTEGER,
  "model_diversity" INTEGER,
  "role_diversity" INTEGER,
  "prompt_diversity" INTEGER,
  "max_evaluations" INTEGER,
  "n_evaluators" INTEGER,
  "pearson" REAL,
  "spearman" REAL,
  "top" REAL,
  "bottom" REAL,
  "source" TEXT
);
INSERT INTO "Strategic Configurations" VALUES(1,0,0,0,300,130,0.57,0.405,0.327,0.553,'Table 3');
INSERT INTO "Strategic Configurations" VALUES(1,0,0,1,300,140,0.565,0.414,0.339,0.561,'Table 3');
INSERT INTO "Strategic Configurations" VALUES(1,1,0,0,300,140,0.572,0.412,0.334,0.555,'Table 3');
INSERT INTO "Strategic Configurations" VALUES(1,0,1,0,300,130,0.58,0.415,0.344,0.559,'Table 3');
INSERT INTO "Strategic Configurations" VALUES(1,1,0,1,300,130,0.584,0.429,0.351,0.563,'Table 3');
INSERT INTO "Strategic Configurations" VALUES(1,0,1,1,300,140,0.572,0.419,0.347,0.571,'Table 3');
INSERT INTO "Strategic Configurations" VALUES(1,1,1,0,300,140,0.579,0.417,0.342,0.559,'Table 3');
INSERT INTO "Strategic Configurations" VALUES(1,1,1,1,300,130,0.59,0.427,0.353,0.568,'Table 3');
INSERT INTO "Strategic Configurations" VALUES(1,0,0,1,600,70,0.614,0.445,0.363,0.577,'Table 3');
INSERT INTO "Strategic Configurations" VALUES(1,1,0,0,2100,20,0.648,0.461,0.41,0.6,'Table 3');
INSERT INTO "Strategic Configurations" VALUES(1,0,1,0,3000,13,0.633,0.455,0.354,0.585,'Table 3');
INSERT INTO "Strategic Configurations" VALUES(1,1,0,1,3858,10,0.657,0.473,0.42,0.6,'Table 3');
INSERT INTO "Strategic Configurations" VALUES(1,0,1,1,6000,7,0.654,0.486,0.371,0.586,'Table 3');
INSERT INTO "Strategic Configurations" VALUES(1,1,1,0,20711,2,0.67,0.486,0.5,0.6,'Table 3');
INSERT INTO "Strategic Configurations" VALUES(1,1,1,1,37878,1,0.675,0.463,0.5,0.6,'Table 3');
INSERT INTO "Strategic Configurations" VALUES(2,0,0,0,300,120,0.505,0.525,0.349,0.543,'Table 4');
INSERT INTO "Strategic Configurations" VALUES(2,0,0,1,300,120,0.514,0.538,0.365,0.543,'Table 4');
INSERT INTO "Strategic Configurations" VALUES(2,1,0,0,300,120,0.518,0.542,0.366,0.548,'Table 4');
INSERT INTO "Strategic Configurations" VALUES(2,0,1,0,300,120,0.532,0.547,0.362,0.539,'Table 4');
INSERT INTO "Strategic Configurations" VALUES(2,1,0,1,300,120,0.523,0.55,0.368,0.561,'Table 4');
INSERT INTO "Strategic Configurations" VALUES(2,0,1,1,300,120,0.539,0.559,0.382,0.546,'Table 4');
INSERT INTO "Strategic Configurations" VALUES(2,1,1,0,300,120,0.548,0.569,0.377,0.549,'Table 4');
INSERT INTO "Strategic Configurations" VALUES(2,1,1,1,300,120,0.548,0.572,0.37,0.549,'Table 4');
INSERT INTO "Strategic Configurations" VALUES(2,0,0,1,600,60,0.546,0.573,0.365,0.568,'Table 4');
INSERT INTO "Strategic Configurations" VALUES(2,1,0,0,1800,20,0.586,0.637,0.385,0.62,'Table 4');
INSERT INTO "Strategic Configurations" VALUES(2,0,1,0,3000,12,0.589,0.61,0.358,0.525,'Table 4');
INSERT INTO "Strategic Configurations" VALUES(2,1,0,1,3600,10,0.598,0.659,0.41,0.63,'Table 4');
INSERT INTO "Strategic Configurations" VALUES(2,0,1,1,6000,6,0.617,0.629,0.367,0.533,'Table 4');
INSERT INTO "Strategic Configurations" VALUES(2,1,1,0,17998,2,0.654,0.69,0.4,0.55,'Table 4');
INSERT INTO "Strategic Configurations" VALUES(2,1,1,1,35975,1,0.663,0.72,0.4,0.6,'Table 4');
CREATE TABLE "Strategic Marginal Contrasts" (
"study" INTEGER,
  "factor" TEXT,
  "metric" TEXT,
  "average_marginal_difference" REAL
);
INSERT INTO "Strategic Marginal Contrasts" VALUES(1,'model_diversity','pearson',0.0095);
INSERT INTO "Strategic Marginal Contrasts" VALUES(1,'model_diversity','spearman',0.008);
INSERT INTO "Strategic Marginal Contrasts" VALUES(1,'model_diversity','top',0.00575);
INSERT INTO "Strategic Marginal Contrasts" VALUES(1,'model_diversity','bottom',0.00025);
INSERT INTO "Strategic Marginal Contrasts" VALUES(1,'role_diversity','pearson',0.0075);
INSERT INTO "Strategic Marginal Contrasts" VALUES(1,'role_diversity','spearman',0.0045);
INSERT INTO "Strategic Marginal Contrasts" VALUES(1,'role_diversity','top',0.00875);
INSERT INTO "Strategic Marginal Contrasts" VALUES(1,'role_diversity','bottom',0.00625);
INSERT INTO "Strategic Marginal Contrasts" VALUES(1,'prompt_diversity','pearson',0.0025);
INSERT INTO "Strategic Marginal Contrasts" VALUES(1,'prompt_diversity','spearman',0.01);
INSERT INTO "Strategic Marginal Contrasts" VALUES(1,'prompt_diversity','top',0.01075);
INSERT INTO "Strategic Marginal Contrasts" VALUES(1,'prompt_diversity','bottom',0.00925);
INSERT INTO "Strategic Marginal Contrasts" VALUES(2,'model_diversity','pearson',0.01175);
INSERT INTO "Strategic Marginal Contrasts" VALUES(2,'model_diversity','spearman',0.016);
INSERT INTO "Strategic Marginal Contrasts" VALUES(2,'model_diversity','top',0.00575);
INSERT INTO "Strategic Marginal Contrasts" VALUES(2,'model_diversity','bottom',0.009);
INSERT INTO "Strategic Marginal Contrasts" VALUES(2,'role_diversity','pearson',0.02675);
INSERT INTO "Strategic Marginal Contrasts" VALUES(2,'role_diversity','spearman',0.023);
INSERT INTO "Strategic Marginal Contrasts" VALUES(2,'role_diversity','top',0.01075);
INSERT INTO "Strategic Marginal Contrasts" VALUES(2,'role_diversity','bottom',-0.003);
INSERT INTO "Strategic Marginal Contrasts" VALUES(2,'prompt_diversity','pearson',0.00525);
INSERT INTO "Strategic Marginal Contrasts" VALUES(2,'prompt_diversity','spearman',0.009);
INSERT INTO "Strategic Marginal Contrasts" VALUES(2,'prompt_diversity','top',0.00775);
INSERT INTO "Strategic Marginal Contrasts" VALUES(2,'prompt_diversity','bottom',0.005);
CREATE TABLE "Strategic Restriction Contrasts" (
"study" INTEGER,
  "removed" TEXT,
  "metric" TEXT,
  "full" REAL,
  "restricted" REAL,
  "full_minus_restricted" REAL
);
INSERT INTO "Strategic Restriction Contrasts" VALUES(1,'model_diversity','pearson',0.59,0.572,0.018);
INSERT INTO "Strategic Restriction Contrasts" VALUES(1,'model_diversity','spearman',0.427,0.419,0.008);
INSERT INTO "Strategic Restriction Contrasts" VALUES(1,'model_diversity','top',0.353,0.347,0.006);
INSERT INTO "Strategic Restriction Contrasts" VALUES(1,'model_diversity','bottom',0.568,0.571,-0.003);
INSERT INTO "Strategic Restriction Contrasts" VALUES(1,'role_diversity','pearson',0.59,0.584,0.006);
INSERT INTO "Strategic Restriction Contrasts" VALUES(1,'role_diversity','spearman',0.427,0.429,-0.002);
INSERT INTO "Strategic Restriction Contrasts" VALUES(1,'role_diversity','top',0.353,0.351,0.002);
INSERT INTO "Strategic Restriction Contrasts" VALUES(1,'role_diversity','bottom',0.568,0.563,0.005);
INSERT INTO "Strategic Restriction Contrasts" VALUES(1,'prompt_diversity','pearson',0.59,0.579,0.011);
INSERT INTO "Strategic Restriction Contrasts" VALUES(1,'prompt_diversity','spearman',0.427,0.417,0.01);
INSERT INTO "Strategic Restriction Contrasts" VALUES(1,'prompt_diversity','top',0.353,0.342,0.011);
INSERT INTO "Strategic Restriction Contrasts" VALUES(1,'prompt_diversity','bottom',0.568,0.559,0.009);
INSERT INTO "Strategic Restriction Contrasts" VALUES(2,'model_diversity','pearson',0.548,0.539,0.009);
INSERT INTO "Strategic Restriction Contrasts" VALUES(2,'model_diversity','spearman',0.572,0.559,0.013);
INSERT INTO "Strategic Restriction Contrasts" VALUES(2,'model_diversity','top',0.37,0.382,-0.012);
INSERT INTO "Strategic Restriction Contrasts" VALUES(2,'model_diversity','bottom',0.549,0.546,0.003);
INSERT INTO "Strategic Restriction Contrasts" VALUES(2,'role_diversity','pearson',0.548,0.523,0.025);
INSERT INTO "Strategic Restriction Contrasts" VALUES(2,'role_diversity','spearman',0.572,0.55,0.022);
INSERT INTO "Strategic Restriction Contrasts" VALUES(2,'role_diversity','top',0.37,0.368,0.002);
INSERT INTO "Strategic Restriction Contrasts" VALUES(2,'role_diversity','bottom',0.549,0.561,-0.012);
INSERT INTO "Strategic Restriction Contrasts" VALUES(2,'prompt_diversity','pearson',0.548,0.548,0.0);
INSERT INTO "Strategic Restriction Contrasts" VALUES(2,'prompt_diversity','spearman',0.572,0.569,0.003);
INSERT INTO "Strategic Restriction Contrasts" VALUES(2,'prompt_diversity','top',0.37,0.377,-0.007);
INSERT INTO "Strategic Restriction Contrasts" VALUES(2,'prompt_diversity','bottom',0.549,0.549,0.0);
CREATE TABLE "Strategic Scale Contrasts" (
"study" INTEGER,
  "metric" TEXT,
  "mixed_300" REAL,
  "comprehensive" REAL,
  "difference" REAL
);
INSERT INTO "Strategic Scale Contrasts" VALUES(1,'pearson',0.59,0.675,0.085);
INSERT INTO "Strategic Scale Contrasts" VALUES(1,'spearman',0.427,0.463,0.036);
INSERT INTO "Strategic Scale Contrasts" VALUES(1,'top',0.353,0.5,0.147);
INSERT INTO "Strategic Scale Contrasts" VALUES(1,'bottom',0.568,0.6,0.032);
INSERT INTO "Strategic Scale Contrasts" VALUES(2,'pearson',0.548,0.663,0.115);
INSERT INTO "Strategic Scale Contrasts" VALUES(2,'spearman',0.572,0.72,0.148);
INSERT INTO "Strategic Scale Contrasts" VALUES(2,'top',0.37,0.4,0.03);
INSERT INTO "Strategic Scale Contrasts" VALUES(2,'bottom',0.549,0.6,0.051);
CREATE TABLE "Threshold Audit" (
"arm" TEXT,
  "threshold" REAL,
  "n" INTEGER,
  "practice_pass" INTEGER,
  "exam_pass" INTEGER,
  "mismatch" INTEGER,
  "false_reject" INTEGER,
  "coverage" REAL,
  "conditional_mismatch" REAL,
  "mismatch_low" REAL,
  "mismatch_high" REAL,
  "joint_mismatch" REAL
);
INSERT INTO "Threshold Audit" VALUES('control',0.4,1170,519,467,172,120,0.44358974,0.33140655,0.25096938,0.41823381,0.14700855);
INSERT INTO "Threshold Audit" VALUES('control',0.5,1170,364,365,124,125,0.31111111,0.34065934,0.25052195,0.44128807,0.10598291);
INSERT INTO "Threshold Audit" VALUES('control',0.6,1170,289,257,130,98,0.24700855,0.44982699,0.36584794,0.55282391,0.11111111);
INSERT INTO "Threshold Audit" VALUES('control',0.7,1170,173,176,83,86,0.14786325,0.47976879,0.38709368,0.63935165,0.07094017);
INSERT INTO "Threshold Audit" VALUES('vanilla',0.4,986,748,388,420,60,0.75862069,0.56149733,0.43242948,0.67857501,0.42596349);
INSERT INTO "Threshold Audit" VALUES('vanilla',0.5,986,512,295,302,85,0.51926978,0.58984375,0.45090871,0.7286664,0.30628803);
INSERT INTO "Threshold Audit" VALUES('vanilla',0.6,986,432,174,317,59,0.43813387,0.7337963,0.62960174,0.84031626,0.32150101);
INSERT INTO "Threshold Audit" VALUES('vanilla',0.7,986,232,99,185,52,0.23529412,0.79741379,0.682537,0.91085682,0.18762677);
INSERT INTO "Threshold Audit" VALUES('augmented',0.4,1099,921,444,512,35,0.83803458,0.55591748,0.45956155,0.65,0.46587807);
INSERT INTO "Threshold Audit" VALUES('augmented',0.5,1099,814,357,508,51,0.74067334,0.62407862,0.53024248,0.71175947,0.4622384);
INSERT INTO "Threshold Audit" VALUES('augmented',0.6,1099,763,257,555,49,0.69426752,0.72739187,0.62852971,0.82096463,0.50500455);
INSERT INTO "Threshold Audit" VALUES('augmented',0.7,1099,609,173,490,54,0.55414013,0.8045977,0.72351445,0.88051797,0.44585987);
COMMIT;
