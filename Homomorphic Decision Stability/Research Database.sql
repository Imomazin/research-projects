BEGIN TRANSACTION;
CREATE TABLE "Batch Results" (
"dataset" TEXT,
  "configuration" TEXT,
  "phase" TEXT,
  "trial" INTEGER,
  "layout" TEXT,
  "quantized" INTEGER,
  "batch" INTEGER,
  "rows" INTEGER,
  "input_ciphertexts" INTEGER,
  "output_ciphertexts" INTEGER,
  "input_bytes" INTEGER,
  "output_bytes" INTEGER,
  "plain_input_bytes" INTEGER,
  "plain_compute_ms" REAL,
  "encrypt_ms" REAL,
  "server_ms" REAL,
  "decrypt_ms" REAL,
  "total_ms" REAL
);
INSERT INTO "Batch Results" VALUES('Adult','Compact-low','Calibration',0,'Column',0,1,2048,100,1,7799331,46457,1638400,0.0667450000765,318.147671,60.3980939998,0.442221000092,378.987986);
INSERT INTO "Batch Results" VALUES('Adult','Compact-low','Test',1,'Column',0,1,2048,100,1,7799255,46327,1638400,0.0457854999695,312.015788,59.2634049999,0.578917999985,371.858111);
INSERT INTO "Batch Results" VALUES('Adult','Compact-low','Test',1,'Column',0,2,2048,100,1,7799859,46378,1638400,0.0428555001272,346.829913,74.8686249999,0.440666999901,422.139205);
INSERT INTO "Batch Results" VALUES('Adult','Compact-low','Test',1,'Column',0,3,2048,100,1,7799766,46367,1638400,0.0522735000122,322.87392,66.829561,0.442049999954,390.145531);
INSERT INTO "Batch Results" VALUES('Adult','Compact-low','Test',1,'Column',0,4,2048,100,1,7799807,46394,1638400,0.0384270000504,306.04042,64.3242919999,0.457208999898,370.821921);
INSERT INTO "Batch Results" VALUES('Adult','Compact-low','Test',1,'Column',0,5,2048,100,1,7799982,46534,1638400,0.0435465000337,343.909663,74.728683,0.465913999826,419.10426);
INSERT INTO "Batch Results" VALUES('Adult','Compact-low','Test',1,'Column',0,6,2048,100,1,7799352,46361,1638400,0.0461015001638,383.635353,80.0881050001,0.692310000071,464.415768);
INSERT INTO "Batch Results" VALUES('Adult','Compact-low','Test',1,'Column',0,7,2048,100,1,7799298,46388,1638400,0.0425549999345,299.350458,56.021126,0.570721999975,355.942306);
INSERT INTO "Batch Results" VALUES('Adult','Compact-low','Test',1,'Column',0,8,1945,100,1,7799336,46413,1556000,0.039554500021,344.238201,62.0589030001,0.487376000034,406.78448);
INSERT INTO "Batch Results" VALUES('Adult','Compact-low','Test',2,'Column',0,1,2048,100,1,7799093,46384,1638400,0.0418230000651,325.232507,59.5390319999,0.497865000041,385.269404);
INSERT INTO "Batch Results" VALUES('Adult','Compact-low','Test',2,'Column',0,2,2048,100,1,7799622,46373,1638400,0.045335499919,313.824115,64.9611820001,0.550714000128,379.336011);
INSERT INTO "Batch Results" VALUES('Adult','Compact-low','Test',2,'Column',0,3,2048,100,1,7800382,46360,1638400,0.0476690001087,320.492695,63.0922639999,0.587012999924,384.171972);
INSERT INTO "Batch Results" VALUES('Adult','Compact-low','Test',2,'Column',0,4,2048,100,1,7800326,46365,1638400,0.0485009999247,359.629444,63.083296,0.522120000096,423.23486);
INSERT INTO "Batch Results" VALUES('Adult','Compact-low','Test',2,'Column',0,5,2048,100,1,7800091,46373,1638400,0.0437370000873,339.9551,63.7139109999,0.457668999908,404.12668);
INSERT INTO "Batch Results" VALUES('Adult','Compact-low','Test',2,'Column',0,6,2048,100,1,7799373,46317,1638400,0.0481000001309,330.743292,64.0838860001,0.778993000044,395.606171);
INSERT INTO "Batch Results" VALUES('Adult','Compact-low','Test',2,'Column',0,7,2048,100,1,7799748,46550,1638400,0.0453500000294,320.911953,58.4905229998,0.574218000052,379.976694);
INSERT INTO "Batch Results" VALUES('Adult','Compact-low','Test',2,'Column',0,8,1945,100,1,7799115,46368,1556000,0.049408000079,328.853793,65.1171050002,0.453952000011,394.42485);
INSERT INTO "Batch Results" VALUES('Adult','Compact','Calibration',0,'Column',0,1,2048,100,1,8379288,46367,1638400,0.0598669999745,350.626027,53.8682240001,0.505187999923,404.999439);
INSERT INTO "Batch Results" VALUES('Adult','Compact','Test',1,'Column',0,1,2048,100,1,8380200,46361,1638400,0.0529644999187,328.726078,53.9023289999,0.523613000056,383.15202);
INSERT INTO "Batch Results" VALUES('Adult','Compact','Test',1,'Column',0,2,2048,100,1,8380585,46575,1638400,0.0429259998491,335.063748,59.224962,0.558247999987,394.846958);
INSERT INTO "Batch Results" VALUES('Adult','Compact','Test',1,'Column',0,3,2048,100,1,8379822,46396,1638400,0.0681079999777,349.443098,54.2891549999,0.489668000024,404.221921);
INSERT INTO "Batch Results" VALUES('Adult','Compact','Test',1,'Column',0,4,2048,100,1,8379776,46322,1638400,0.0433160000248,311.386035,56.822346,0.590668000048,368.799049);
INSERT INTO "Batch Results" VALUES('Adult','Compact','Test',1,'Column',0,5,2048,100,1,8379387,46346,1638400,0.0405254999641,338.96376,69.6930520001,0.494938000105,409.15175);
INSERT INTO "Batch Results" VALUES('Adult','Compact','Test',1,'Column',0,6,2048,100,1,8379758,46419,1638400,0.0444429999916,334.654509,51.3279020002,0.501360000111,386.483771);
INSERT INTO "Batch Results" VALUES('Adult','Compact','Test',1,'Column',0,7,2048,100,1,8379024,46353,1638400,0.0468929999042,348.513955,60.409244,0.471633999841,409.394833);
INSERT INTO "Batch Results" VALUES('Adult','Compact','Test',1,'Column',0,8,1945,100,1,8379930,46383,1556000,0.0444284998812,314.628766,64.774008,0.554460000014,379.957234);
INSERT INTO "Batch Results" VALUES('Adult','Compact','Test',2,'Column',0,1,2048,100,1,8379125,46442,1638400,0.0451949998969,361.186102,61.7147899999,0.771076000063,423.671968);
INSERT INTO "Batch Results" VALUES('Adult','Compact','Test',2,'Column',0,2,2048,100,1,8379057,46366,1638400,0.0388079999248,363.433595,69.535315,0.669504999882,433.638415);
INSERT INTO "Batch Results" VALUES('Adult','Compact','Test',2,'Column',0,3,2048,100,1,8380298,46335,1638400,0.0500789999496,340.481215,53.030675,0.528080000076,394.03997);
INSERT INTO "Batch Results" VALUES('Adult','Compact','Test',2,'Column',0,4,2048,100,1,8378780,46389,1638400,0.0459754997864,364.280795,62.1694829999,0.521899000043,426.972177);
INSERT INTO "Batch Results" VALUES('Adult','Compact','Test',2,'Column',0,5,2048,100,1,8378941,46394,1638400,0.0455904999981,341.496582,66.3370780002,0.516327999998,408.349988);
INSERT INTO "Batch Results" VALUES('Adult','Compact','Test',2,'Column',0,6,2048,100,1,8379204,46343,1638400,0.0461964999558,343.389287,51.312071,0.502894999925,395.204253);
INSERT INTO "Batch Results" VALUES('Adult','Compact','Test',2,'Column',0,7,2048,100,1,8380919,46358,1638400,0.0425750000868,300.04478,70.107936,0.534513000166,370.687229);
INSERT INTO "Batch Results" VALUES('Adult','Compact','Test',2,'Column',0,8,1945,100,1,8379333,46422,1556000,0.0483210000675,368.115701,51.710489,0.501240999904,420.327431);
INSERT INTO "Batch Results" VALUES('Adult','Wide','Calibration',0,'Column',0,1,2048,100,1,23506498,131217,1638400,0.0574130000314,458.386802,104.324975,0.730581999989,563.442359);
INSERT INTO "Batch Results" VALUES('Adult','Wide','Test',1,'Column',0,1,4096,100,1,23506652,131217,3276800,0.0701365000568,534.867482,129.240044,0.843023000052,664.950549);
INSERT INTO "Batch Results" VALUES('Adult','Wide','Test',1,'Column',0,2,4096,100,1,23507989,131217,3276800,0.082985999994,575.70267,128.978969,0.784423000179,705.466062);
INSERT INTO "Batch Results" VALUES('Adult','Wide','Test',1,'Column',0,3,4096,100,1,23505634,131217,3276800,0.0772700000089,521.731039,105.928787,0.744737000205,628.404563);
INSERT INTO "Batch Results" VALUES('Adult','Wide','Test',1,'Column',0,4,3993,100,1,23507128,131217,3194400,0.0871034999145,450.267671,100.391261,0.734597999835,551.39353);
INSERT INTO "Batch Results" VALUES('Adult','Wide','Test',2,'Column',0,1,4096,100,1,23507559,131217,3276800,0.0735529999947,473.118578,108.45144,2.38162799994,583.951646);
INSERT INTO "Batch Results" VALUES('Adult','Wide','Test',2,'Column',0,2,4096,100,1,23506759,131217,3276800,0.0884565000888,470.339986,103.852393,0.879208999919,575.071588);
INSERT INTO "Batch Results" VALUES('Adult','Wide','Test',2,'Column',0,3,4096,100,1,23506042,131217,3276800,0.0764685000759,482.940139,98.7886660001,0.764523999998,582.493329);
INSERT INTO "Batch Results" VALUES('Adult','Wide','Test',2,'Column',0,4,3993,100,1,23507782,131217,3194400,0.0790084999753,467.513884,109.758456,0.84051699983,578.112857);
INSERT INTO "Batch Results" VALUES('Adult','Wide','Calibration',0,'Column',1,1,2048,100,1,23508678,131217,1638400,0.0547025001142,423.460146,101.588496,0.762059999863,525.810702);
INSERT INTO "Batch Results" VALUES('Adult','Wide','Test',1,'Column',1,1,4096,100,1,23507296,131217,3276800,0.0897034999216,484.000809,110.182608,0.79145499994,594.974872);
INSERT INTO "Batch Results" VALUES('Adult','Wide','Test',1,'Column',1,2,4096,100,1,23507006,131217,3276800,0.0757025000639,478.574647,99.7775039999,0.887356000021,579.239507);
INSERT INTO "Batch Results" VALUES('Adult','Wide','Test',1,'Column',1,3,4096,100,1,23506966,131217,3276800,0.0861314999638,439.706462,99.6413770001,0.738607000094,540.086446);
INSERT INTO "Batch Results" VALUES('Adult','Wide','Test',1,'Column',1,4,3993,100,1,23508406,131217,3194400,0.08252549998,486.792796,114.698176,0.766239000019,602.257211);
INSERT INTO "Batch Results" VALUES('Bank','Compact-low','Calibration',0,'Column',0,1,2048,58,1,4523144,46328,950272,0.0342690000543,174.093284,39.123168,0.642616000026,213.859068);
INSERT INTO "Batch Results" VALUES('Bank','Compact-low','Test',1,'Column',0,1,2048,58,1,4523942,46373,950272,0.0356919999467,196.670713,41.1699399999,0.770336000016,238.610989);
INSERT INTO "Batch Results" VALUES('Bank','Compact-low','Test',1,'Column',0,2,2048,58,1,4523412,46480,950272,0.0307675000513,199.596546,42.257122,0.537998999935,242.391667);
INSERT INTO "Batch Results" VALUES('Bank','Compact-low','Test',1,'Column',0,3,2048,58,1,4524136,46354,950272,0.0280880000209,192.980674,39.6063970001,0.516931000166,233.104002);
INSERT INTO "Batch Results" VALUES('Bank','Compact-low','Test',1,'Column',0,4,2048,58,1,4523887,46444,950272,0.0313544999808,183.758546,36.2964230001,0.532929999987,220.587899);
INSERT INTO "Batch Results" VALUES('Bank','Compact-low','Test',1,'Column',0,5,46,58,1,4523840,46371,21344,0.00258999993093,183.215357,42.5775540001,0.478569000028,226.27148);
INSERT INTO "Batch Results" VALUES('Bank','Compact-low','Test',2,'Column',0,1,2048,58,1,4523754,46473,950272,0.0347955001052,189.738382,37.5106310002,0.688833000138,227.937846);
INSERT INTO "Batch Results" VALUES('Bank','Compact-low','Test',2,'Column',0,2,2048,58,1,4523860,46629,950272,0.0333075000672,186.354681,35.8436819999,0.528180999914,222.726544);
INSERT INTO "Batch Results" VALUES('Bank','Compact-low','Test',2,'Column',0,3,2048,58,1,4523796,46374,950272,0.0270310000051,183.777192,38.614815,0.624171999982,223.016179);
INSERT INTO "Batch Results" VALUES('Bank','Compact-low','Test',2,'Column',0,4,2048,58,1,4524302,46486,950272,0.0270159998909,214.610389,37.9040409999,0.503124000039,253.017554);
INSERT INTO "Batch Results" VALUES('Bank','Compact-low','Test',2,'Column',0,5,46,58,1,4523493,46370,21344,0.00260000000708,164.752149,32.424725,0.439184000017,197.616058);
INSERT INTO "Batch Results" VALUES('Bank','Compact','Calibration',0,'Column',0,1,2048,58,1,4860148,46375,950272,0.0304824998602,177.143128,36.0031969999,0.525826999918,213.672152);
INSERT INTO "Batch Results" VALUES('Bank','Compact','Test',1,'Column',0,1,2048,58,1,4859642,46515,950272,0.0265249998774,180.048525,36.8510380001,0.503625999903,217.403189);
INSERT INTO "Batch Results" VALUES('Bank','Compact','Test',1,'Column',0,2,2048,58,1,4860398,46468,950272,0.0348900000099,185.555131,32.4971750001,0.638858999824,218.691165);
INSERT INTO "Batch Results" VALUES('Bank','Compact','Test',1,'Column',0,3,2048,58,1,4860777,46394,950272,0.0358720000368,181.134033,32.3246220001,0.523323000176,213.981978);
INSERT INTO "Batch Results" VALUES('Bank','Compact','Test',1,'Column',0,4,2048,58,1,4860305,46362,950272,0.0220759999938,189.244787,35.0704359999,0.535605000099,224.850828);
INSERT INTO "Batch Results" VALUES('Bank','Compact','Test',1,'Column',0,5,46,58,1,4860341,46360,21344,0.00257000012789,159.736209,33.5688980001,0.337222999893,193.64233);
INSERT INTO "Batch Results" VALUES('Bank','Compact','Test',2,'Column',0,1,2048,58,1,4860783,46356,950272,0.0344350000378,178.7886,38.8932709999,0.601519000018,218.28339);
INSERT INTO "Batch Results" VALUES('Bank','Compact','Test',2,'Column',0,2,2048,58,1,4859793,46438,950272,0.0273609999567,257.147038,43.669065,0.488077000016,301.30418);
INSERT INTO "Batch Results" VALUES('Bank','Compact','Test',2,'Column',0,3,2048,58,1,4859422,46362,950272,0.0284585000481,186.272197,34.2624000001,0.639700999949,221.174298);
INSERT INTO "Batch Results" VALUES('Bank','Compact','Test',2,'Column',0,4,2048,58,1,4860681,46372,950272,0.0261445000069,180.881288,33.793699,1.0752679999,215.750255);
INSERT INTO "Batch Results" VALUES('Bank','Compact','Test',2,'Column',0,5,46,58,1,4860182,46340,21344,0.0025944999652,164.338035,30.8687089998,0.352111000102,195.558855);
INSERT INTO "Batch Results" VALUES('Bank','Wide','Calibration',0,'Column',0,1,2048,58,1,13634837,131217,950272,0.0383119999897,251.939131,58.5705949999,0.682701000012,311.192427);
INSERT INTO "Batch Results" VALUES('Bank','Wide','Test',1,'Column',0,1,4096,58,1,13635168,131217,1900544,0.0587854998885,262.242599,56.6427569999,0.753915000008,319.639271);
INSERT INTO "Batch Results" VALUES('Bank','Wide','Test',1,'Column',0,2,4096,58,1,13634101,131217,1900544,0.0502150000539,254.318618,63.236704,0.813526999904,318.368849);
INSERT INTO "Batch Results" VALUES('Bank','Wide','Test',1,'Column',0,3,46,58,1,13634187,131216,21344,0.00260450004134,251.232744,58.7703799999,0.467556999996,310.470681);
INSERT INTO "Batch Results" VALUES('Bank','Wide','Test',2,'Column',0,1,4096,58,1,13634141,131217,1900544,0.0539115000283,303.174651,67.913044,0.822323999833,371.910019);
INSERT INTO "Batch Results" VALUES('Bank','Wide','Test',2,'Column',0,2,4096,58,1,13633282,131217,1900544,0.0466074999422,256.590311,65.062841,0.813577000052,322.466729);
INSERT INTO "Batch Results" VALUES('Bank','Wide','Test',2,'Column',0,3,46,58,1,13634128,131216,21344,0.00261499988846,245.468786,60.825858,0.50556900003,306.800213);
INSERT INTO "Batch Results" VALUES('Bank','Wide','Calibration',0,'Column',1,1,2048,58,1,13634344,131217,950272,0.0247315000743,259.371732,64.949187,0.835958999814,325.156878);
INSERT INTO "Batch Results" VALUES('Bank','Wide','Test',1,'Column',1,1,4096,58,1,13633589,131217,1900544,0.0485860001063,301.330838,63.424566,0.786035999889,365.54144);
INSERT INTO "Batch Results" VALUES('Bank','Wide','Test',1,'Column',1,2,4096,58,1,13635437,131217,1900544,0.0415880000219,272.964291,61.5831000002,0.82062000013,335.368011);
INSERT INTO "Batch Results" VALUES('Bank','Wide','Test',1,'Column',1,3,46,58,1,13633473,131216,21344,0.00255499989726,237.13819,61.3978819998,0.470623000059,299.006695);
CREATE TABLE "Bibliographic Register" (
"key" TEXT,
  "authors" TEXT,
  "title" TEXT,
  "venue" TEXT,
  "url" TEXT
);
INSERT INTO "Bibliographic Register" VALUES('Gentry','C. Gentry','Fully homomorphic encryption using ideal lattices','Proc. 41st ACM STOC, 2009, pp. 169-178','https://doi.org/10.1145/1536414.1536440');
INSERT INTO "Bibliographic Register" VALUES('LWE','O. Regev','On lattices, learning with errors, random linear codes, and cryptography','J. ACM, vol. 56, no. 6, 2009','https://doi.org/10.1145/1568318.1568324');
INSERT INTO "Bibliographic Register" VALUES('RLWE','V. Lyubashevsky, C. Peikert and O. Regev','On ideal lattices and learning with errors over rings','Proc. EUROCRYPT, 2010, pp. 1-23','https://doi.org/10.1007/978-3-642-13190-5_1');
INSERT INTO "Bibliographic Register" VALUES('BGV','Z. Brakerski, C. Gentry and V. Vaikuntanathan','(Leveled) fully homomorphic encryption without bootstrapping','Proc. ITCS, 2012, pp. 309-325','https://doi.org/10.1145/2090236.2090262');
INSERT INTO "Bibliographic Register" VALUES('CKKS','J. H. Cheon, A. Kim, M. Kim and Y. Song','Homomorphic encryption for arithmetic of approximate numbers','Proc. ASIACRYPT, 2017, pp. 409-437','https://doi.org/10.1007/978-3-319-70694-8_15');
INSERT INTO "Bibliographic Register" VALUES('Boot','J. H. Cheon, K. Han, A. Kim, M. Kim and Y. Song','Bootstrapping for approximate homomorphic encryption','Proc. EUROCRYPT, 2018','https://eprint.iacr.org/2018/153');
INSERT INTO "Bibliographic Register" VALUES('RNS','J. H. Cheon, K. Han, A. Kim, M. Kim and Y. Song','A full RNS variant of approximate homomorphic encryption','Proc. SAC, 2018','https://eprint.iacr.org/2018/931');
INSERT INTO "Bibliographic Register" VALUES('SIMD','N. P. Smart and F. Vercauteren','Fully homomorphic SIMD operations','Des. Codes Cryptogr., vol. 71, pp. 57-81, 2014','https://doi.org/10.1007/s10623-012-9720-4');
INSERT INTO "Bibliographic Register" VALUES('HElib','S. Halevi and V. Shoup','Algorithms in HElib','Proc. CRYPTO, 2014','https://doi.org/10.1007/978-3-662-44371-2_31');
INSERT INTO "Bibliographic Register" VALUES('LinearTransform','S. Halevi and V. Shoup','Faster homomorphic linear transformations in HElib','Proc. CRYPTO, 2018','https://doi.org/10.1007/978-3-319-96884-1_4');
INSERT INTO "Bibliographic Register" VALUES('HEsurvey','A. Acar, H. Aksu, A. S. Uluagac and M. Conti','A survey on homomorphic encryption schemes: Theory and implementation','ACM Comput. Surv., 2018','https://doi.org/10.1145/3214303');
INSERT INTO "Bibliographic Register" VALUES('Standard','HomomorphicEncryption.org','Homomorphic Encryption Standard','2018','https://homomorphicencryption.org/standard/');
INSERT INTO "Bibliographic Register" VALUES('Guidelines','HomomorphicEncryption.org','Security guidelines for implementing homomorphic encryption','2024','https://homomorphicencryption.org/security-guidelines/');
INSERT INTO "Bibliographic Register" VALUES('CPA','B. Li and D. Micciancio','On the security of homomorphic encryption on approximate numbers','Proc. EUROCRYPT, 2021','https://eprint.iacr.org/2020/1533');
INSERT INTO "Bibliographic Register" VALUES('SEAL','Microsoft','Microsoft SEAL','Software and documentation','https://github.com/microsoft/SEAL');
INSERT INTO "Bibliographic Register" VALUES('TenSEAL','A. Benaissa, B. Retiat, B. Cebere and A. E. Belfedhal','TenSEAL: A library for encrypted tensor operations using homomorphic encryption','arXiv:2104.03152, 2021','https://arxiv.org/abs/2104.03152');
INSERT INTO "Bibliographic Register" VALUES('OpenFHE','OpenFHE project','OpenFHE documentation','Software documentation','https://openfhe-development.readthedocs.io/en/latest/');
INSERT INTO "Bibliographic Register" VALUES('Concrete','Zama','Concrete ML documentation','Software documentation','https://docs.zama.ai/concrete-ml');
INSERT INTO "Bibliographic Register" VALUES('Graepel','T. Graepel, K. Lauter and M. Naehrig','ML confidential: Machine learning on encrypted data','Proc. ICISC, 2012','https://www.microsoft.com/en-us/research/publication/ml-confidential-machine-learning-on-encrypted-data-2/');
INSERT INTO "Bibliographic Register" VALUES('CryptoNets','R. Gilad-Bachrach et al.','CryptoNets: Applying neural networks to encrypted data with high throughput and accuracy','Proc. ICML, PMLR, vol. 48, pp. 201-210, 2016','https://proceedings.mlr.press/v48/gilad-bachrach16.html');
INSERT INTO "Bibliographic Register" VALUES('CryptoDL','E. Hesamifard, H. Takabi and M. Ghasemi','CryptoDL: Deep neural networks over encrypted data','arXiv:1711.05189, 2017','https://arxiv.org/abs/1711.05189');
INSERT INTO "Bibliographic Register" VALUES('CHET','R. Dathathri et al.','CHET: An optimizing compiler for fully-homomorphic neural-network inferencing','Proc. ACM PLDI, 2019','https://doi.org/10.1145/3314221.3314628');
INSERT INTO "Bibliographic Register" VALUES('EVA','R. Dathathri et al.','EVA: An encrypted vector arithmetic language and compiler for efficient homomorphic computation','Proc. ACM PLDI, 2020','https://doi.org/10.1145/3385412.3386023');
INSERT INTO "Bibliographic Register" VALUES('nGraph','F. Boemer et al.','nGraph-HE: A graph compiler for deep learning on homomorphically encrypted data','2019','https://arxiv.org/abs/1810.10121');
INSERT INTO "Bibliographic Register" VALUES('LoLa','A. Brutzkus, R. Gilad-Bachrach and O. Elisha','Low latency privacy preserving inference','Proc. ICML, PMLR, vol. 97, 2019','https://proceedings.mlr.press/v97/brutzkus19a.html');
INSERT INTO "Bibliographic Register" VALUES('HELayers','E. Aharoni et al.','HeLayers: A tile tensors framework for large neural networks on encrypted data','Proc. Privacy Enhancing Technologies, 2023','https://www.petsymposium.org/popets/2023/popets-2023-0020.php');
INSERT INTO "Bibliographic Register" VALUES('ChenLR','H. Chen et al.','Logistic regression over encrypted data from fully homomorphic encryption','BMC Med. Genomics, vol. 11, 2018','https://doi.org/10.1186/s12920-018-0397-z');
INSERT INTO "Bibliographic Register" VALUES('KimLR','A. Kim, Y. Song, M. Kim, K. Lee and J. H. Cheon','Logistic regression model training based on the approximate homomorphic encryption','BMC Med. Genomics, vol. 11, 2018','https://doi.org/10.1186/s12920-018-0401-7');
INSERT INTO "Bibliographic Register" VALUES('SecureML','P. Mohassel and Y. Zhang','SecureML: A system for scalable privacy-preserving machine learning','Proc. IEEE Symp. Security Privacy, 2017, pp. 19-38','https://doi.org/10.1109/SP.2017.12');
INSERT INTO "Bibliographic Register" VALUES('ABY3','P. Mohassel and P. Rindal','ABY3: A mixed protocol framework for machine learning','Proc. ACM CCS, 2018','https://ladnir.github.io/publications/2018/04/30/aby3.html');
INSERT INTO "Bibliographic Register" VALUES('Gazelle','C. Juvekar, V. Vaikuntanathan and A. Chandrakasan','GAZELLE: A low latency framework for secure neural network inference','Proc. USENIX Security, 2018','https://www.usenix.org/conference/usenixsecurity18/presentation/juvekar');
INSERT INTO "Bibliographic Register" VALUES('Chameleon','M. S. Riazi et al.','Chameleon: A hybrid secure computation framework for machine learning applications','Proc. ACM AsiaCCS, 2018','https://doi.org/10.1145/3196494.3196522');
INSERT INTO "Bibliographic Register" VALUES('Delphi','P. Mishra, R. Lehmkuhl, A. Srinivasan, W. Zheng and R. A. Popa','Delphi: A cryptographic inference service for neural networks','Proc. USENIX Security, 2020','https://www.usenix.org/conference/usenixsecurity20/presentation/mishra');
INSERT INTO "Bibliographic Register" VALUES('DP','C. Dwork, F. McSherry, K. Nissim and A. Smith','Calibrating noise to sensitivity in private data analysis','Proc. TCC, 2006','https://doi.org/10.1007/11681878_14');
INSERT INTO "Bibliographic Register" VALUES('Federated','H. B. McMahan et al.','Communication-efficient learning of deep networks from decentralized data','Proc. AISTATS, PMLR, vol. 54, 2017','https://proceedings.mlr.press/v54/mcmahan17a.html');
INSERT INTO "Bibliographic Register" VALUES('Bonawitz','K. Bonawitz et al.','Practical secure aggregation for privacy-preserving machine learning','Proc. ACM CCS, 2017','https://doi.org/10.1145/3133956.3133982');
INSERT INTO "Bibliographic Register" VALUES('Outsource','R. Gennaro, C. Gentry and B. Parno','Non-interactive verifiable computing: Outsourcing computation to untrusted workers','Proc. CRYPTO, 2010','https://doi.org/10.1007/978-3-642-14623-7_26');
INSERT INTO "Bibliographic Register" VALUES('TC','C. K. Chow','On optimum recognition error and reject tradeoff','IEEE Trans. Inf. Theory, vol. 16, no. 1, pp. 41-46, 1970','https://doi.org/10.1109/TIT.1970.1054406');
INSERT INTO "Bibliographic Register" VALUES('Selective','Y. Geifman and R. El-Yaniv','Selective classification for deep neural networks','Proc. NeurIPS, 2017','https://proceedings.neurips.cc/paper/2017/hash/4a8423d5e91fda00bb7e46540e2b0cf1-Abstract.html');
INSERT INTO "Bibliographic Register" VALUES('Riskcontrol','A. N. Angelopoulos and S. Bates','Conformal prediction: A gentle introduction','Found. Trends Mach. Learn., 2023','https://doi.org/10.1561/9781638281597');
INSERT INTO "Bibliographic Register" VALUES('Calibration','C. Guo, G. Pleiss, Y. Sun and K. Q. Weinberger','On calibration of modern neural networks','Proc. ICML, PMLR, vol. 70, 2017','https://proceedings.mlr.press/v70/guo17a.html');
INSERT INTO "Bibliographic Register" VALUES('Brier','G. W. Brier','Verification of forecasts expressed in terms of probability','Mon. Weather Rev., vol. 78, no. 1, pp. 1-3, 1950','https://doi.org/10.1175/1520-0493(1950)078%3C0001:VOFEIT%3E2.0.CO;2');
INSERT INTO "Bibliographic Register" VALUES('PR','T. Saito and M. Rehmsmeier','The precision-recall plot is more informative than the ROC plot when evaluating binary classifiers on imbalanced datasets','PLOS One, vol. 10, no. 3, 2015','https://doi.org/10.1371/journal.pone.0118432');
INSERT INTO "Bibliographic Register" VALUES('Decision','A. J. Vickers and E. B. Elkin','Decision curve analysis: A novel method for evaluating prediction models','Med. Decis. Making, vol. 26, no. 6, pp. 565-574, 2006','https://doi.org/10.1177/0272989X06295361');
INSERT INTO "Bibliographic Register" VALUES('Fair','M. Hardt, E. Price and N. Srebro','Equality of opportunity in supervised learning','Proc. NeurIPS, 2016','https://arxiv.org/abs/1610.02413');
INSERT INTO "Bibliographic Register" VALUES('Bias','N. Mehrabi, F. Morstatter, N. Saxena, K. Lerman and A. Galstyan','A survey on bias and fairness in machine learning','ACM Comput. Surv., 2021','https://doi.org/10.1145/3457607');
INSERT INTO "Bibliographic Register" VALUES('FairAwareness','C. Dwork, M. Hardt, T. Pitassi, O. Reingold and R. Zemel','Fairness through awareness','Proc. ITCS, 2012','https://arxiv.org/abs/1104.3913');
INSERT INTO "Bibliographic Register" VALUES('ModelCards','M. Mitchell et al.','Model cards for model reporting','Proc. ACM FAT*, 2019','https://doi.org/10.1145/3287560.3287596');
INSERT INTO "Bibliographic Register" VALUES('Datasheets','T. Gebru et al.','Datasheets for datasets','Commun. ACM, vol. 64, no. 12, pp. 86-92, 2021','https://doi.org/10.1145/3458723');
INSERT INTO "Bibliographic Register" VALUES('Accountability','I. D. Raji et al.','Closing the AI accountability gap: Defining an end-to-end framework for internal algorithmic auditing','Proc. ACM FAccT, 2020','https://doi.org/10.1145/3351095.3372873');
INSERT INTO "Bibliographic Register" VALUES('Debt','D. Sculley et al.','Hidden technical debt in machine learning systems','Proc. NeurIPS, 2015','https://papers.nips.cc/paper/5656-hidden-technical-debt-in-machine-learning-systems');
INSERT INTO "Bibliographic Register" VALUES('Bank','S. Moro, P. Cortez and P. Rita','A data-driven approach to predict the success of bank telemarketing','Decis. Support Syst., vol. 62, pp. 22-31, 2014','https://doi.org/10.1016/j.dss.2014.03.001');
INSERT INTO "Bibliographic Register" VALUES('AdultData','B. Becker and R. Kohavi','Adult','UCI Machine Learning Repository, 1996','https://doi.org/10.24432/C5XW20');
INSERT INTO "Bibliographic Register" VALUES('BankData','S. Moro, P. Rita and P. Cortez','Bank Marketing','UCI Machine Learning Repository, 2014','https://doi.org/10.24432/C5K306');
INSERT INTO "Bibliographic Register" VALUES('Scikit','F. Pedregosa et al.','Scikit-learn: Machine learning in Python','J. Mach. Learn. Res., vol. 12, pp. 2825-2830, 2011','https://jmlr.org/papers/v12/pedregosa11a.html');
INSERT INTO "Bibliographic Register" VALUES('OwnFed','I. J. Enang, J. L. Leevy, P. Billion-Polak and T. M. Khoshgoftaar','Resilience of federated learning for credit risk forecasting under heterogeneity, label noise and partial participation','IEEE Access, 2026','https://doi.org/10.1109/ACCESS.2026.3743719');
INSERT INTO "Bibliographic Register" VALUES('OwnAuthentic','I. Enang, P. Mukala and U. Nkereuwem','Authentic intelligence in digital strategy systems: A socio-technical analysis of human-accountable decision governance','Systems, vol. 14, no. 3, Art. 259, 2026','https://doi.org/10.3390/systems14030259');
INSERT INTO "Bibliographic Register" VALUES('OwnICS','I. Enang, I. Enang and I. J. Akpan','Cybersecurity risk in industrial control systems in Industry 4.0','Systems, vol. 14, no. 7, Art. 837, 2026','https://doi.org/10.3390/systems14070837');
INSERT INTO "Bibliographic Register" VALUES('OwnCloud','I. Enang, P. Mukala, I. J. Okpanum, A. Ahmadu and P. Kiplagat','Project management capability and resistance in cloud transformation: Configurational evidence from African e-commerce','J. Theor. Appl. Electron. Commer. Res., vol. 20, no. 4, Art. 329, 2025','https://doi.org/10.3390/jtaer20040329');
INSERT INTO "Bibliographic Register" VALUES('OwnStrategy','I. Enang','Strategy in motion: An auditable decision architecture for strategic recalibration in volatile markets','Strategy Leadership, 2026','https://doi.org/10.1108/SL-05-2026-0211');
INSERT INTO "Bibliographic Register" VALUES('OwnDiagnosis','O. Newton, I. Enang, E. Adebowale and V. Odofin','The diagnosis-delivery gap: When evidence cannot become differentiated commitment','Strategy Leadership, 2026','https://doi.org/10.1108/SL-09-2026-0482');
CREATE TABLE "Context Setup" (
"dataset" TEXT,
  "configuration" TEXT,
  "phase" TEXT,
  "trial" INTEGER,
  "layout" TEXT,
  "quantized" INTEGER,
  "degree" INTEGER,
  "coefficient_bits" TEXT,
  "sum_bits" INTEGER,
  "scale_bits" INTEGER,
  "slots" INTEGER,
  "public_context_bytes" INTEGER,
  "context_setup_ms" REAL
);
INSERT INTO "Context Setup" VALUES('Adult','Compact-low','Calibration',0,'Column',0,4096,'36;20;36',92,20,2048,122820,12.7213370001);
INSERT INTO "Context Setup" VALUES('Adult','Compact-low','Test',1,'Column',0,4096,'36;20;36',92,20,2048,122813,13.704772);
INSERT INTO "Context Setup" VALUES('Adult','Compact-low','Test',2,'Column',0,4096,'36;20;36',92,20,2048,123530,18.382003);
INSERT INTO "Context Setup" VALUES('Adult','Compact','Calibration',0,'Column',0,4096,'36;30;36',102,30,2048,128952,20.90616);
INSERT INTO "Context Setup" VALUES('Adult','Compact','Test',1,'Column',0,4096,'36;30;36',102,30,2048,128822,15.815185);
INSERT INTO "Context Setup" VALUES('Adult','Compact','Test',2,'Column',0,4096,'36;30;36',102,30,2048,128997,14.484622);
INSERT INTO "Context Setup" VALUES('Adult','Wide','Calibration',0,'Column',0,8192,'60;40;60',160,40,4096,363530,24.6390860002);
INSERT INTO "Context Setup" VALUES('Adult','Wide','Test',1,'Column',0,8192,'60;40;60',160,40,4096,363726,20.879887);
INSERT INTO "Context Setup" VALUES('Adult','Wide','Test',2,'Column',0,8192,'60;40;60',160,40,4096,363518,19.926039);
INSERT INTO "Context Setup" VALUES('Adult','Wide','Calibration',0,'Column',1,8192,'60;40;60',160,40,4096,363451,19.084611);
INSERT INTO "Context Setup" VALUES('Adult','Wide','Test',1,'Column',1,8192,'60;40;60',160,40,4096,363742,20.0728140001);
INSERT INTO "Context Setup" VALUES('Adult','Compact','Packing',0,'Column',0,4096,'36;30;36',102,30,2048,128983,14.8187829999);
INSERT INTO "Context Setup" VALUES('Adult','Compact','Packing',0,'Row',0,4096,'36;30;36',102,30,2048,5928684,168.152668);
INSERT INTO "Context Setup" VALUES('Bank','Compact-low','Calibration',0,'Column',0,4096,'36;20;36',92,20,2048,122708,14.791279);
INSERT INTO "Context Setup" VALUES('Bank','Compact-low','Test',1,'Column',0,4096,'36;20;36',92,20,2048,122818,13.828984);
INSERT INTO "Context Setup" VALUES('Bank','Compact-low','Test',2,'Column',0,4096,'36;20;36',92,20,2048,122805,15.8283820001);
INSERT INTO "Context Setup" VALUES('Bank','Compact','Calibration',0,'Column',0,4096,'36;30;36',102,30,2048,128837,14.1036949998);
INSERT INTO "Context Setup" VALUES('Bank','Compact','Test',1,'Column',0,4096,'36;30;36',102,30,2048,128957,13.8841799998);
INSERT INTO "Context Setup" VALUES('Bank','Compact','Test',2,'Column',0,4096,'36;30;36',102,30,2048,128859,14.651971);
INSERT INTO "Context Setup" VALUES('Bank','Wide','Calibration',0,'Column',0,8192,'60;40;60',160,40,4096,363536,18.9745639998);
INSERT INTO "Context Setup" VALUES('Bank','Wide','Test',1,'Column',0,8192,'60;40;60',160,40,4096,363457,18.783727);
INSERT INTO "Context Setup" VALUES('Bank','Wide','Test',2,'Column',0,8192,'60;40;60',160,40,4096,363522,19.4370319999);
INSERT INTO "Context Setup" VALUES('Bank','Wide','Calibration',0,'Column',1,8192,'60;40;60',160,40,4096,363579,20.225173);
INSERT INTO "Context Setup" VALUES('Bank','Wide','Test',1,'Column',1,8192,'60;40;60',160,40,4096,363432,19.4946709999);
INSERT INTO "Context Setup" VALUES('Bank','Compact','Packing',0,'Column',0,4096,'36;30;36',102,30,2048,128919,13.1328789999);
INSERT INTO "Context Setup" VALUES('Bank','Compact','Packing',0,'Row',0,4096,'36;30;36',102,30,2048,5930201,196.102071);
CREATE TABLE "Data Audit" (
"dataset" TEXT,
  "raw_train" INTEGER,
  "raw_test" INTEGER,
  "unknown_rows_original_train" INTEGER,
  "unknown_rows_original_test" INTEGER,
  "source" TEXT,
  "training" INTEGER,
  "calibration" INTEGER,
  "test" INTEGER,
  "encoded_features" INTEGER,
  "active_features" INTEGER,
  "train_positive" REAL,
  "calibration_positive" REAL,
  "test_positive" REAL,
  "excluded" TEXT,
  "iterations" INTEGER,
  "test_score_min" REAL,
  "test_score_max" REAL
);
INSERT INTO "Data Audit" VALUES('Adult',32561,16281,2399,1221,'adult.data; adult.test',26048,6513,16281,100,100,0.24082463145,0.240749270689,0.236226276027,'fnlwgt; race; sex',349,-9.20394135314,22.8737800683);
INSERT INTO "Data Audit" VALUES('Bank',32950,8238,9500,1200,'bank-additional-full.csv in source order',26360,6590,8238,58,58,0.047875569044,0.127162367223,0.308327263899,'duration; age group',308,-6.99456314415,-1.23203079175);
CREATE TABLE "Decision Agreement" (
"dataset" TEXT,
  "configuration" TEXT,
  "trial" INTEGER,
  "quantized" INTEGER,
  "threshold" REAL,
  "n" INTEGER,
  "base_positive" INTEGER,
  "encrypted_positive" INTEGER,
  "flips" INTEGER,
  "negative_to_positive" INTEGER,
  "positive_to_negative" INTEGER,
  "base_accuracy" REAL,
  "encrypted_accuracy" REAL,
  "base_true_positive" INTEGER,
  "encrypted_true_positive" INTEGER,
  "base_false_positive" INTEGER,
  "encrypted_false_positive" INTEGER,
  "guard_radius" REAL,
  "accepted" INTEGER,
  "deferred" INTEGER,
  "accepted_flips" INTEGER,
  "deferred_flips" INTEGER,
  "error_exceeds_guard" INTEGER
);
INSERT INTO "Decision Agreement" VALUES('Adult','Compact-low',1,0,0.05,16281,9789,9792,9,6,3,0.625882931024,0.625698667158,3772,3772,6017,6020,0.489815853838,14195,2086,0,9,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Compact-low',1,0,0.1,16281,8243,8264,21,21,0,0.707941772618,0.706897610712,3667,3669,4576,4595,0.489815853838,14212,2069,0,21,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Compact-low',1,0,0.15,16281,7192,7229,37,37,0,0.757385909956,0.755481850009,3544,3547,3648,3682,0.489815853838,14048,2233,0,37,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Compact-low',1,0,0.2,16281,6347,6405,58,58,0,0.789140716172,0.787175234936,3380,3393,2967,3012,0.489815853838,13898,2383,0,58,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Compact-low',1,0,0.5,16281,3084,3179,95,95,0,0.851974694429,0.851790430563,2260,2306,824,873,0.489815853838,14469,1812,0,95,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Compact-low',1,0,0.8,16281,1138,1190,52,52,0,0.820526994656,0.822246790738,1031,1071,107,119,0.489815853838,15377,904,0,52,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Compact-low',2,0,0.05,16281,9789,9787,16,7,9,0.625882931024,0.625637245869,3772,3769,6017,6018,0.489815853838,14194,2087,0,16,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Compact-low',2,0,0.1,16281,8243,8262,21,20,1,0.707941772618,0.707020453289,3667,3669,4576,4593,0.489815853838,14205,2076,0,21,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Compact-low',2,0,0.15,16281,7192,7236,44,44,0,0.757385909956,0.755051900989,3544,3547,3648,3689,0.489815853838,14030,2251,0,44,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Compact-low',2,0,0.2,16281,6347,6413,66,66,0,0.789140716172,0.786929549782,3380,3395,2967,3018,0.489815853838,13905,2376,0,66,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Compact-low',2,0,0.5,16281,3084,3181,97,97,0,0.851974694429,0.852650328604,2260,2314,824,867,0.489815853838,14469,1812,0,97,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Compact-low',2,0,0.8,16281,1138,1192,54,54,0,0.820526994656,0.822369633315,1031,1073,107,119,0.489815853838,15372,909,0,54,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Compact',1,0,0.05,16281,9789,9789,0,0,0,0.625882931024,0.625882931024,3772,3772,6017,6017,0.00141276322477,16270,11,0,0,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Compact',1,0,0.1,16281,8243,8243,0,0,0,0.707941772618,0.707941772618,3667,3667,4576,4576,0.00141276322477,16275,6,0,0,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Compact',1,0,0.15,16281,7192,7192,0,0,0,0.757385909956,0.757385909956,3544,3544,3648,3648,0.00141276322477,16279,2,0,0,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Compact',1,0,0.2,16281,6347,6347,0,0,0,0.789140716172,0.789140716172,3380,3380,2967,2967,0.00141276322477,16277,4,0,0,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Compact',1,0,0.5,16281,3084,3084,0,0,0,0.851974694429,0.851974694429,2260,2260,824,824,0.00141276322477,16271,10,0,0,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Compact',1,0,0.8,16281,1138,1139,1,1,0,0.820526994656,0.820465573368,1031,1031,107,108,0.00141276322477,16276,5,0,1,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Compact',2,0,0.05,16281,9789,9789,0,0,0,0.625882931024,0.625882931024,3772,3772,6017,6017,0.00141276322477,16270,11,0,0,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Compact',2,0,0.1,16281,8243,8243,0,0,0,0.707941772618,0.707941772618,3667,3667,4576,4576,0.00141276322477,16275,6,0,0,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Compact',2,0,0.15,16281,7192,7192,0,0,0,0.757385909956,0.757385909956,3544,3544,3648,3648,0.00141276322477,16279,2,0,0,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Compact',2,0,0.2,16281,6347,6347,0,0,0,0.789140716172,0.789140716172,3380,3380,2967,2967,0.00141276322477,16277,4,0,0,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Compact',2,0,0.5,16281,3084,3084,0,0,0,0.851974694429,0.851974694429,2260,2260,824,824,0.00141276322477,16271,10,0,0,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Compact',2,0,0.8,16281,1138,1139,1,1,0,0.820526994656,0.820465573368,1031,1031,107,108,0.00141276322477,16276,5,0,1,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Wide',1,0,0.05,16281,9789,9789,0,0,0,0.625882931024,0.625882931024,3772,3772,6017,6017,4.14083129999e-06,16281,0,0,0,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Wide',1,0,0.1,16281,8243,8243,0,0,0,0.707941772618,0.707941772618,3667,3667,4576,4576,4.14083129999e-06,16281,0,0,0,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Wide',1,0,0.15,16281,7192,7192,0,0,0,0.757385909956,0.757385909956,3544,3544,3648,3648,4.14083129999e-06,16281,0,0,0,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Wide',1,0,0.2,16281,6347,6347,0,0,0,0.789140716172,0.789140716172,3380,3380,2967,2967,4.14083129999e-06,16281,0,0,0,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Wide',1,0,0.5,16281,3084,3084,0,0,0,0.851974694429,0.851974694429,2260,2260,824,824,4.14083129999e-06,16281,0,0,0,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Wide',1,0,0.8,16281,1138,1138,0,0,0,0.820526994656,0.820526994656,1031,1031,107,107,4.14083129999e-06,16280,1,0,0,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Wide',2,0,0.05,16281,9789,9789,0,0,0,0.625882931024,0.625882931024,3772,3772,6017,6017,4.14083129999e-06,16281,0,0,0,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Wide',2,0,0.1,16281,8243,8243,0,0,0,0.707941772618,0.707941772618,3667,3667,4576,4576,4.14083129999e-06,16281,0,0,0,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Wide',2,0,0.15,16281,7192,7192,0,0,0,0.757385909956,0.757385909956,3544,3544,3648,3648,4.14083129999e-06,16281,0,0,0,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Wide',2,0,0.2,16281,6347,6347,0,0,0,0.789140716172,0.789140716172,3380,3380,2967,2967,4.14083129999e-06,16281,0,0,0,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Wide',2,0,0.5,16281,3084,3084,0,0,0,0.851974694429,0.851974694429,2260,2260,824,824,4.14083129999e-06,16281,0,0,0,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Wide',2,0,0.8,16281,1138,1138,0,0,0,0.820526994656,0.820526994656,1031,1031,107,107,4.14083129999e-06,16280,1,0,0,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Wide',1,1,0.05,16281,9779,9779,0,0,0,0.626374301333,0.626374301333,3771,3771,6008,6008,4.17170350256e-06,16281,0,0,0,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Wide',1,1,0.1,16281,8235,8235,0,0,0,0.708433142927,0.708433142927,3667,3667,4568,4568,4.17170350256e-06,16281,0,0,0,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Wide',1,1,0.15,16281,7187,7187,0,0,0,0.757447331245,0.757447331245,3542,3542,3645,3645,4.17170350256e-06,16281,0,0,0,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Wide',1,1,0.2,16281,6340,6340,0,0,0,0.789324980038,0.789324980038,3378,3378,2962,2962,4.17170350256e-06,16281,0,0,0,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Wide',1,1,0.5,16281,3078,3078,0,0,0,0.851851851852,0.851851851852,2256,2256,822,822,4.17170350256e-06,16281,0,0,0,0);
INSERT INTO "Decision Agreement" VALUES('Adult','Wide',1,1,0.8,16281,1135,1135,0,0,0,0.820465573368,0.820465573368,1029,1029,106,106,4.17170350256e-06,16281,0,0,0,0);
INSERT INTO "Decision Agreement" VALUES('Bank','Compact-low',1,0,0.05,8238,1060,1063,9,6,3,0.699441612042,0.699320223355,562,563,498,500,0.0632405260157,7906,332,0,9,3);
INSERT INTO "Decision Agreement" VALUES('Bank','Compact-low',1,0,0.1,8238,143,148,5,5,0,0.694950230639,0.695314396698,85,89,58,59,0.0632405260157,8180,58,0,5,3);
INSERT INTO "Decision Agreement" VALUES('Bank','Compact-low',1,0,0.15,8238,9,11,2,2,0,0.692279679534,0.692279679534,7,8,2,3,0.0632405260157,8231,7,0,2,3);
INSERT INTO "Decision Agreement" VALUES('Bank','Compact-low',1,0,0.2,8238,1,1,0,0,0,0.691794124788,0.691794124788,1,1,0,0,0.0632405260157,8238,0,0,0,3);
INSERT INTO "Decision Agreement" VALUES('Bank','Compact-low',1,0,0.5,8238,0,0,0,0,0,0.691672736101,0.691672736101,0,0,0,0,0.0632405260157,8238,0,0,0,3);
INSERT INTO "Decision Agreement" VALUES('Bank','Compact-low',1,0,0.8,8238,0,0,0,0,0,0.691672736101,0.691672736101,0,0,0,0,0.0632405260157,8238,0,0,0,3);
INSERT INTO "Decision Agreement" VALUES('Bank','Compact-low',2,0,0.05,8238,1060,1062,10,6,4,0.699441612042,0.698956057295,562,561,498,501,0.0632405260157,7905,333,0,10,2);
INSERT INTO "Decision Agreement" VALUES('Bank','Compact-low',2,0,0.1,8238,143,146,3,3,0,0.694950230639,0.695071619325,85,87,58,59,0.0632405260157,8178,60,0,3,2);
INSERT INTO "Decision Agreement" VALUES('Bank','Compact-low',2,0,0.15,8238,9,11,2,2,0,0.692279679534,0.692279679534,7,8,2,3,0.0632405260157,8231,7,0,2,2);
INSERT INTO "Decision Agreement" VALUES('Bank','Compact-low',2,0,0.2,8238,1,1,0,0,0,0.691794124788,0.691794124788,1,1,0,0,0.0632405260157,8238,0,0,0,2);
INSERT INTO "Decision Agreement" VALUES('Bank','Compact-low',2,0,0.5,8238,0,0,0,0,0,0.691672736101,0.691672736101,0,0,0,0,0.0632405260157,8238,0,0,0,2);
INSERT INTO "Decision Agreement" VALUES('Bank','Compact-low',2,0,0.8,8238,0,0,0,0,0,0.691672736101,0.691672736101,0,0,0,0,0.0632405260157,8238,0,0,0,2);
INSERT INTO "Decision Agreement" VALUES('Bank','Compact',1,0,0.05,8238,1060,1060,0,0,0,0.699441612042,0.699441612042,562,562,498,498,0.000149814592094,8236,2,0,0,43);
INSERT INTO "Decision Agreement" VALUES('Bank','Compact',1,0,0.1,8238,143,143,0,0,0,0.694950230639,0.694950230639,85,85,58,58,0.000149814592094,8238,0,0,0,43);
INSERT INTO "Decision Agreement" VALUES('Bank','Compact',1,0,0.15,8238,9,9,0,0,0,0.692279679534,0.692279679534,7,7,2,2,0.000149814592094,8238,0,0,0,43);
INSERT INTO "Decision Agreement" VALUES('Bank','Compact',1,0,0.2,8238,1,1,0,0,0,0.691794124788,0.691794124788,1,1,0,0,0.000149814592094,8238,0,0,0,43);
INSERT INTO "Decision Agreement" VALUES('Bank','Compact',1,0,0.5,8238,0,0,0,0,0,0.691672736101,0.691672736101,0,0,0,0,0.000149814592094,8238,0,0,0,43);
INSERT INTO "Decision Agreement" VALUES('Bank','Compact',1,0,0.8,8238,0,0,0,0,0,0.691672736101,0.691672736101,0,0,0,0,0.000149814592094,8238,0,0,0,43);
INSERT INTO "Decision Agreement" VALUES('Bank','Compact',2,0,0.05,8238,1060,1060,0,0,0,0.699441612042,0.699441612042,562,562,498,498,0.000149814592094,8236,2,0,0,41);
INSERT INTO "Decision Agreement" VALUES('Bank','Compact',2,0,0.1,8238,143,143,0,0,0,0.694950230639,0.694950230639,85,85,58,58,0.000149814592094,8238,0,0,0,41);
INSERT INTO "Decision Agreement" VALUES('Bank','Compact',2,0,0.15,8238,9,9,0,0,0,0.692279679534,0.692279679534,7,7,2,2,0.000149814592094,8238,0,0,0,41);
INSERT INTO "Decision Agreement" VALUES('Bank','Compact',2,0,0.2,8238,1,1,0,0,0,0.691794124788,0.691794124788,1,1,0,0,0.000149814592094,8238,0,0,0,41);
INSERT INTO "Decision Agreement" VALUES('Bank','Compact',2,0,0.5,8238,0,0,0,0,0,0.691672736101,0.691672736101,0,0,0,0,0.000149814592094,8238,0,0,0,41);
INSERT INTO "Decision Agreement" VALUES('Bank','Compact',2,0,0.8,8238,0,0,0,0,0,0.691672736101,0.691672736101,0,0,0,0,0.000149814592094,8238,0,0,0,41);
INSERT INTO "Decision Agreement" VALUES('Bank','Wide',1,0,0.05,8238,1060,1060,0,0,0,0.699441612042,0.699441612042,562,562,498,498,4.46493552048e-07,8238,0,0,0,38);
INSERT INTO "Decision Agreement" VALUES('Bank','Wide',1,0,0.1,8238,143,143,0,0,0,0.694950230639,0.694950230639,85,85,58,58,4.46493552048e-07,8238,0,0,0,38);
INSERT INTO "Decision Agreement" VALUES('Bank','Wide',1,0,0.15,8238,9,9,0,0,0,0.692279679534,0.692279679534,7,7,2,2,4.46493552048e-07,8238,0,0,0,38);
INSERT INTO "Decision Agreement" VALUES('Bank','Wide',1,0,0.2,8238,1,1,0,0,0,0.691794124788,0.691794124788,1,1,0,0,4.46493552048e-07,8238,0,0,0,38);
INSERT INTO "Decision Agreement" VALUES('Bank','Wide',1,0,0.5,8238,0,0,0,0,0,0.691672736101,0.691672736101,0,0,0,0,4.46493552048e-07,8238,0,0,0,38);
INSERT INTO "Decision Agreement" VALUES('Bank','Wide',1,0,0.8,8238,0,0,0,0,0,0.691672736101,0.691672736101,0,0,0,0,4.46493552048e-07,8238,0,0,0,38);
INSERT INTO "Decision Agreement" VALUES('Bank','Wide',2,0,0.05,8238,1060,1060,0,0,0,0.699441612042,0.699441612042,562,562,498,498,4.46493552048e-07,8238,0,0,0,35);
INSERT INTO "Decision Agreement" VALUES('Bank','Wide',2,0,0.1,8238,143,143,0,0,0,0.694950230639,0.694950230639,85,85,58,58,4.46493552048e-07,8238,0,0,0,35);
INSERT INTO "Decision Agreement" VALUES('Bank','Wide',2,0,0.15,8238,9,9,0,0,0,0.692279679534,0.692279679534,7,7,2,2,4.46493552048e-07,8238,0,0,0,35);
INSERT INTO "Decision Agreement" VALUES('Bank','Wide',2,0,0.2,8238,1,1,0,0,0,0.691794124788,0.691794124788,1,1,0,0,4.46493552048e-07,8238,0,0,0,35);
INSERT INTO "Decision Agreement" VALUES('Bank','Wide',2,0,0.5,8238,0,0,0,0,0,0.691672736101,0.691672736101,0,0,0,0,4.46493552048e-07,8238,0,0,0,35);
INSERT INTO "Decision Agreement" VALUES('Bank','Wide',2,0,0.8,8238,0,0,0,0,0,0.691672736101,0.691672736101,0,0,0,0,4.46493552048e-07,8238,0,0,0,35);
INSERT INTO "Decision Agreement" VALUES('Bank','Wide',1,1,0.05,8238,1078,1078,0,0,0,0.699198834669,0.699198834669,570,570,508,508,4.43541755463e-07,8238,0,0,0,34);
INSERT INTO "Decision Agreement" VALUES('Bank','Wide',1,1,0.1,8238,150,150,0,0,0,0.695557174071,0.695557174071,91,91,59,59,4.43541755463e-07,8238,0,0,0,34);
INSERT INTO "Decision Agreement" VALUES('Bank','Wide',1,1,0.15,8238,11,11,0,0,0,0.692279679534,0.692279679534,8,8,3,3,4.43541755463e-07,8238,0,0,0,34);
INSERT INTO "Decision Agreement" VALUES('Bank','Wide',1,1,0.2,8238,1,1,0,0,0,0.691794124788,0.691794124788,1,1,0,0,4.43541755463e-07,8238,0,0,0,34);
INSERT INTO "Decision Agreement" VALUES('Bank','Wide',1,1,0.5,8238,0,0,0,0,0,0.691672736101,0.691672736101,0,0,0,0,4.43541755463e-07,8238,0,0,0,34);
INSERT INTO "Decision Agreement" VALUES('Bank','Wide',1,1,0.8,8238,0,0,0,0,0,0.691672736101,0.691672736101,0,0,0,0,4.43541755463e-07,8238,0,0,0,34);
CREATE TABLE "Error Summary" (
"dataset" TEXT,
  "configuration" TEXT,
  "phase" TEXT,
  "trial" INTEGER,
  "quantized" INTEGER,
  "n" INTEGER,
  "mean_abs" REAL,
  "rmse" REAL,
  "p50" REAL,
  "p95" REAL,
  "p99" REAL,
  "maximum" REAL,
  "mean_signed" REAL
);
INSERT INTO "Error Summary" VALUES('Adult','Compact-low','Calibration',0,0,2048,0.0358974570128,0.0478378334244,0.0309393880145,0.0800574948178,0.135942964088,0.39185268227,0.0146735753394);
INSERT INTO "Error Summary" VALUES('Adult','Compact-low','Test',1,0,16281,0.0361056116463,0.0501678663687,0.0303962188724,0.0798615343315,0.144942387465,0.414301600163,0.0143434115641);
INSERT INTO "Error Summary" VALUES('Adult','Compact-low','Test',2,0,16281,0.036155991054,0.0500990364091,0.0305832337301,0.0801717985384,0.142958227851,0.414877694693,0.0143500975344);
INSERT INTO "Error Summary" VALUES('Adult','Compact','Calibration',0,0,2048,0.000101963740587,0.000136882502066,8.76382978872e-05,0.000224963933042,0.000409619911429,0.00113020977982,4.15728888753e-05);
INSERT INTO "Error Summary" VALUES('Adult','Compact','Test',1,0,16281,0.00010304429328,0.000143270647841,8.74149467549e-05,0.000223611601407,0.000416379166216,0.00119190740097,4.12563935859e-05);
INSERT INTO "Error Summary" VALUES('Adult','Compact','Test',2,0,16281,0.000103107035887,0.00014334129428,8.76997686052e-05,0.000224659127926,0.000417141070083,0.00118946667143,4.14028386193e-05);
INSERT INTO "Error Summary" VALUES('Adult','Wide','Calibration',0,0,2048,2.98789149859e-07,4.006114014e-07,2.53827890706e-07,6.65683571399e-07,1.18631707652e-06,3.31186503999e-06,1.2187806605e-07);
INSERT INTO "Error Summary" VALUES('Adult','Wide','Test',1,0,16281,3.01832604206e-07,4.19626395268e-07,2.57770334855e-07,6.56769990393e-07,1.21923806766e-06,3.49394094101e-06,1.20892288099e-07);
INSERT INTO "Error Summary" VALUES('Adult','Wide','Test',2,0,16281,3.01780150736e-07,4.19520603885e-07,2.57579342744e-07,6.55346759304e-07,1.21654825023e-06,3.47073458684e-06,1.20825933702e-07);
INSERT INTO "Error Summary" VALUES('Adult','Wide','Calibration',0,1,2048,2.98467969786e-07,4.0064420044e-07,2.54025183777e-07,6.65984324211e-07,1.19795046731e-06,3.33656280205e-06,1.2121875625e-07);
INSERT INTO "Error Summary" VALUES('Adult','Wide','Test',1,1,16281,3.01501015022e-07,4.19308146531e-07,2.55672027549e-07,6.59028174699e-07,1.21727081197e-06,3.46423522757e-06,1.20159465797e-07);
INSERT INTO "Error Summary" VALUES('Adult','Wide','Test vs original',1,1,16281,0.00435717760361,0.00497634673293,0.00424420053341,0.00850577665494,0.0110953925496,0.016942769213,-0.00400790638465);
INSERT INTO "Error Summary" VALUES('Bank','Compact-low','Calibration',0,0,2048,0.0128277763493,0.0151866675607,0.0116991805107,0.0275539404775,0.0333944885361,0.0505924200126,-0.0121570878012);
INSERT INTO "Error Summary" VALUES('Bank','Compact-low','Test',1,0,8238,0.0153485075555,0.018704069126,0.0136403696629,0.0350446632814,0.0475774056599,0.06531356083,-0.0135009922715);
INSERT INTO "Error Summary" VALUES('Bank','Compact-low','Test',2,0,8238,0.0153763509495,0.018727121226,0.0137144817094,0.034890935338,0.048554105242,0.0765490970395,-0.0136168484298);
INSERT INTO "Error Summary" VALUES('Bank','Compact','Calibration',0,0,2048,3.60721603568e-05,4.17964190205e-05,3.17596404824e-05,7.51871647903e-05,8.69267291373e-05,0.000119850873675,-3.53098196878e-05);
INSERT INTO "Error Summary" VALUES('Bank','Compact','Test',1,0,8238,4.30638776943e-05,5.21918674967e-05,3.87360427998e-05,9.51520255578e-05,0.000137185227262,0.00018710789546,-3.91624854162e-05);
INSERT INTO "Error Summary" VALUES('Bank','Compact','Test',2,0,8238,4.31119391883e-05,5.21876661504e-05,3.88355150662e-05,9.55217371462e-05,0.000137075064207,0.000183410288191,-3.90955222443e-05);
INSERT INTO "Error Summary" VALUES('Bank','Wide','Calibration',0,0,2048,1.05137231059e-07,1.21662053412e-07,9.27975765119e-08,2.1884889887e-07,2.52639042611e-07,3.56394841639e-07,-1.02840053601e-07);
INSERT INTO "Error Summary" VALUES('Bank','Wide','Test',1,0,8238,1.26001804999e-07,1.52547383628e-07,1.13320210327e-07,2.79888593946e-07,3.98845766396e-07,5.488176269e-07,-1.14689854695e-07);
INSERT INTO "Error Summary" VALUES('Bank','Wide','Test',2,0,8238,1.25875869547e-07,1.52457250219e-07,1.12976916267e-07,2.79518580637e-07,3.99973933813e-07,5.48377757426e-07,-1.14322703677e-07);
INSERT INTO "Error Summary" VALUES('Bank','Wide','Calibration',0,1,2048,1.03995019681e-07,1.20400167606e-07,9.18126106253e-08,2.15550661942e-07,2.49703367077e-07,3.54033404371e-07,-1.0151067862e-07);
INSERT INTO "Error Summary" VALUES('Bank','Wide','Test',1,1,8238,1.24732567884e-07,1.51136655753e-07,1.12613964376e-07,2.76097585417e-07,3.96630100523e-07,5.41826409517e-07,-1.13069027444e-07);
INSERT INTO "Error Summary" VALUES('Bank','Wide','Test vs original',1,1,8238,0.0131300966297,0.0167826265202,0.00965159171657,0.0328195069413,0.0398067244668,0.046709829617,0.0122016281021);
CREATE TABLE "Guard Calibration" (
"dataset" TEXT,
  "configuration" TEXT,
  "quantized" INTEGER,
  "calibration_n" INTEGER,
  "calibration_max" REAL,
  "multiplier" REAL,
  "guard" REAL
);
INSERT INTO "Guard Calibration" VALUES('Adult','Compact-low',0,2048,0.39185268227,1.25,0.489815853838);
INSERT INTO "Guard Calibration" VALUES('Adult','Compact',0,2048,0.00113020977982,1.25,0.00141276322477);
INSERT INTO "Guard Calibration" VALUES('Adult','Wide',0,2048,3.31186503999e-06,1.25,4.14083129999e-06);
INSERT INTO "Guard Calibration" VALUES('Adult','Wide',1,2048,3.33656280205e-06,1.25,4.17170350256e-06);
INSERT INTO "Guard Calibration" VALUES('Bank','Compact-low',0,2048,0.0505924200126,1.25,0.0632405260157);
INSERT INTO "Guard Calibration" VALUES('Bank','Compact',0,2048,0.000119850873675,1.25,0.000149814592094);
INSERT INTO "Guard Calibration" VALUES('Bank','Wide',0,2048,3.56394841639e-07,1.25,4.46493552048e-07);
INSERT INTO "Guard Calibration" VALUES('Bank','Wide',1,2048,3.54033404371e-07,1.25,4.43541755463e-07);
CREATE TABLE "Model Performance" (
"dataset" TEXT,
  "method" TEXT,
  "configuration" TEXT,
  "trial" INTEGER,
  "n" INTEGER,
  "accuracy" REAL,
  "balanced_accuracy" REAL,
  "auc" REAL,
  "average_precision" REAL,
  "brier" REAL,
  "logloss" REAL,
  "mean_probability" REAL,
  "positive_predictions" INTEGER
);
INSERT INTO "Model Performance" VALUES('Adult','Plaintext',NULL,0,16281,0.851974694429,0.760679464573,0.904924421344,0.761232767944,0.102017589378,0.318562938409,0.237333048332,3084);
INSERT INTO "Model Performance" VALUES('Adult','CKKS','Compact-low',1,16281,0.851790430563,0.764689458507,0.904930934672,0.76125435725,0.102062524422,0.318687486544,0.241059949002,3179);
INSERT INTO "Model Performance" VALUES('Adult','CKKS','Compact-low',2,16281,0.852650328604,0.765970754632,0.904929721917,0.761275399528,0.102058432383,0.318686279366,0.241063654705,3181);
INSERT INTO "Model Performance" VALUES('Adult','CKKS','Compact',1,16281,0.851974694429,0.760679464573,0.904924661804,0.761239820343,0.102017615091,0.3185630416,0.237343844333,3084);
INSERT INTO "Model Performance" VALUES('Adult','CKKS','Compact',2,16281,0.851974694429,0.760679464573,0.904924515437,0.761240945307,0.102017620867,0.318563059163,0.237343859066,3084);
INSERT INTO "Model Performance" VALUES('Adult','CKKS','Wide',1,16281,0.851974694429,0.760679464573,0.904924640894,0.761239830676,0.102017589498,0.318562938825,0.237333079986,3084);
INSERT INTO "Model Performance" VALUES('Adult','CKKS','Wide',2,16281,0.851974694429,0.760679464573,0.904923909059,0.761238948247,0.102017589507,0.318562938842,0.237333079971,3084);
INSERT INTO "Model Performance" VALUES('Adult','CKKS quantized','Wide',1,16281,0.851851851852,0.760239861947,0.904912283343,0.761208098254,0.10202685165,0.31858013806,0.236911959638,3078);
INSERT INTO "Model Performance" VALUES('Bank','Plaintext',NULL,0,8238,0.691672736101,0.5,0.611056027395,0.436426273328,0.28774755868,1.13273118813,0.0287619060787,0);
INSERT INTO "Model Performance" VALUES('Bank','CKKS','Compact-low',1,8238,0.691672736101,0.5,0.611067911658,0.436483454142,0.287794214729,1.13578458144,0.0286011817358,0);
INSERT INTO "Model Performance" VALUES('Bank','CKKS','Compact-low',2,8238,0.691672736101,0.5,0.611017127159,0.436505880158,0.287800184938,1.13587527057,0.0285963327791,0);
INSERT INTO "Model Performance" VALUES('Bank','CKKS','Compact',1,8238,0.691672736101,0.5,0.611054990976,0.436434385138,0.287747707725,1.13274014102,0.0287614257861,0);
INSERT INTO "Model Performance" VALUES('Bank','CKKS','Compact',2,8238,0.691672736101,0.5,0.611055681922,0.436430404368,0.287747707855,1.13274016003,0.0287614298166,0);
INSERT INTO "Model Performance" VALUES('Bank','CKKS','Wide',1,8238,0.691672736101,0.5,0.611055543733,0.436428778869,0.287747559114,1.13273121435,0.0287619046765,0);
INSERT INTO "Model Performance" VALUES('Bank','CKKS','Wide',2,8238,0.691672736101,0.5,0.611056027395,0.436433704882,0.287747559103,1.13273121421,0.0287619046905,0);
INSERT INTO "Model Performance" VALUES('Bank','CKKS quantized','Wide',1,8238,0.691672736101,0.5,0.612590479323,0.438667899923,0.287444567739,1.12846626589,0.0291021622526,0);
CREATE TABLE "Packing" (
"dataset" TEXT,
  "configuration" TEXT,
  "trial" INTEGER,
  "layout" TEXT,
  "max_abs_error" REAL,
  "rows" INTEGER,
  "input_ciphertexts" INTEGER,
  "output_ciphertexts" INTEGER,
  "input_bytes" INTEGER,
  "output_bytes" INTEGER,
  "plain_input_bytes" INTEGER,
  "plain_compute_ms" REAL,
  "encrypt_ms" REAL,
  "server_ms" REAL,
  "decrypt_ms" REAL,
  "total_ms" REAL
);
INSERT INTO "Packing" VALUES('Adult','Compact',1,'Column',5.48273465528e-05,1,100,1,8380295,46365,800,0.00207899988163,315.034684,54.7225220001,0.568237000145,370.325443);
INSERT INTO "Packing" VALUES('Adult','Compact',1,'Column',0.000262853354576,16,100,1,8379513,46424,12800,0.00229400000535,309.297679,57.673372,0.34451700002,367.315568);
INSERT INTO "Packing" VALUES('Adult','Compact',1,'Column',0.000416226580678,128,100,1,8378440,46361,102400,0.0036165000638,296.703122,66.503912,0.362421000144,363.569455);
INSERT INTO "Packing" VALUES('Adult','Compact',1,'Column',0.000432562326151,512,100,1,8379368,46403,409600,0.0106599999126,308.671312,55.914961,0.376616999973,364.96289);
INSERT INTO "Packing" VALUES('Adult','Compact',1,'Column',0.00112642683624,2048,100,1,8379545,46349,1638400,0.0554844998987,310.847428,51.6158649998,0.508684,362.971977);
INSERT INTO "Packing" VALUES('Adult','Compact',2,'Column',6.17267505838e-05,1,100,1,8379935,46343,800,0.00207399995998,285.169291,58.377382,0.474720000057,344.021393);
INSERT INTO "Packing" VALUES('Adult','Compact',2,'Column',0.000254508056191,16,100,1,8378849,46442,12800,0.00234449992422,272.869906,57.0479069999,0.3826880001,330.300501);
INSERT INTO "Packing" VALUES('Adult','Compact',2,'Column',0.000404489349996,128,100,1,8379615,46332,102400,0.00364150002133,277.206142,53.2866400001,0.369913999923,330.862696);
INSERT INTO "Packing" VALUES('Adult','Compact',2,'Column',0.000430120174295,512,100,1,8379249,46409,409600,0.0103599999566,279.098663,56.9568159999,0.494768999983,336.550248);
INSERT INTO "Packing" VALUES('Adult','Compact',2,'Column',0.00113084643587,2048,100,1,8379077,46357,1638400,0.0565159999533,345.908871,53.989087,0.50190100004,400.399859);
INSERT INTO "Packing" VALUES('Adult','Compact',3,'Column',7.69600935691e-05,1,100,1,8380060,46453,800,0.00206900003832,264.038889,62.6040299998,0.381556000095,327.024475);
INSERT INTO "Packing" VALUES('Adult','Compact',3,'Column',0.00027493854527,16,100,1,8379017,46446,12800,0.00233950000256,315.172499,62.3611559998,0.366326999851,377.899982);
INSERT INTO "Packing" VALUES('Adult','Compact',3,'Column',0.000431927606817,128,100,1,8379824,46396,102400,0.00364200002514,336.83343,63.7443590001,1.08184899995,401.659638);
INSERT INTO "Packing" VALUES('Adult','Compact',3,'Column',0.000444245959537,512,100,1,8377654,46345,409600,0.00964799989015,355.116381,56.3538009999,0.402715000091,411.872897);
INSERT INTO "Packing" VALUES('Adult','Compact',3,'Column',0.00113062547103,2048,100,1,8379861,46348,1638400,0.0565359999891,342.888494,57.8715330001,0.626616000198,401.386643);
INSERT INTO "Packing" VALUES('Adult','Compact',1,'Row',0.00114205641834,1,1,1,83784,46340,800,0.00198400008958,4.26158499997,8.98218099982,0.321984000038,13.5657499998);
INSERT INTO "Packing" VALUES('Adult','Compact',2,'Row',0.00100540321041,1,1,1,83886,46398,800,0.00198850000743,2.98877699999,7.51474899985,0.308649000013,10.8121749999);
INSERT INTO "Packing" VALUES('Adult','Compact',3,'Row',0.000973572485236,1,1,1,83748,46423,800,0.00199400004931,3.30236500013,7.65966000012,0.447198999813,11.4092240001);
INSERT INTO "Packing" VALUES('Adult','Compact',4,'Row',0.00108835707934,1,1,1,83813,46375,800,0.00199850008357,2.95569500001,7.30866200011,0.349536000052,10.6138930002);
INSERT INTO "Packing" VALUES('Adult','Compact',5,'Row',0.0011899856705,1,1,1,83856,46408,800,0.00199399993289,2.84918499994,7.60764300008,0.417784000048,10.8746120001);
INSERT INTO "Packing" VALUES('Adult','Compact',6,'Row',0.00099801572592,1,1,1,83888,46397,800,0.0019785000477,2.86729900003,7.33484999998,0.335069000022,10.537218);
INSERT INTO "Packing" VALUES('Adult','Compact',7,'Row',0.00109217276839,1,1,1,83682,46383,800,0.00199399981648,3.04639600008,7.69931500009,0.351720000152,11.0974310003);
INSERT INTO "Packing" VALUES('Adult','Compact',8,'Row',0.000892920254056,1,1,1,83808,46468,800,0.00199400004931,2.99846500019,8.17259199987,0.391094000079,11.5621510001);
INSERT INTO "Packing" VALUES('Adult','Compact',9,'Row',0.00129377177102,1,1,1,83829,46392,800,0.00198349996936,2.97173499991,8.27194799995,0.31307800021,11.5567610001);
INSERT INTO "Packing" VALUES('Adult','Compact',10,'Row',0.00130168663966,1,1,1,83752,46377,800,0.00198400008958,2.98194499989,7.74681400019,0.353002000134,11.0817610002);
INSERT INTO "Packing" VALUES('Adult','Compact',11,'Row',0.00131927386308,1,1,1,83760,46378,800,0.00198399997316,3.63592100004,7.24912999989,0.393138000043,11.278189);
INSERT INTO "Packing" VALUES('Adult','Compact',12,'Row',0.00102781464129,1,1,1,83805,46343,800,0.00199849996716,2.90715400013,7.75374600012,0.738034999929,11.3989350002);
INSERT INTO "Packing" VALUES('Adult','Compact',13,'Row',0.00119823232502,1,1,1,83699,46306,800,0.00213399995118,2.75465800008,7.06152800005,0.680836999789,10.4970229999);
INSERT INTO "Packing" VALUES('Adult','Compact',14,'Row',0.00109473477194,1,1,1,83775,46338,800,0.00197900005151,3.46263599978,7.25388900004,0.309800999938,11.0263259998);
INSERT INTO "Packing" VALUES('Adult','Compact',15,'Row',0.00128982861415,1,1,1,83778,46370,800,0.00197350000963,2.80029399996,7.19299399992,0.33661200013,10.3299);
INSERT INTO "Packing" VALUES('Adult','Compact',16,'Row',0.00109200601827,1,1,1,83820,46442,800,0.00197849993128,2.887017,7.60067000007,0.323216000106,10.8109030002);
INSERT INTO "Packing" VALUES('Adult','Compact',17,'Row',0.00103574590019,1,1,1,83732,46362,800,0.0019785000477,2.87906099996,7.00987100019,0.311624000082,10.2005560002);
INSERT INTO "Packing" VALUES('Adult','Compact',18,'Row',0.00129041996683,1,1,1,83727,46347,800,0.00197350000963,2.66948799998,7.83335600002,0.521738999989,11.024583);
INSERT INTO "Packing" VALUES('Adult','Compact',19,'Row',0.0007890804539,1,1,1,83734,46360,800,0.00201399985235,3.16579900007,8.1520440001,0.314661000157,11.6325040003);
INSERT INTO "Packing" VALUES('Adult','Compact',20,'Row',0.00107836989272,1,1,1,83792,46364,800,0.00198850000743,2.97089300002,7.09513999987,0.308448999887,10.3744819998);
INSERT INTO "Packing" VALUES('Adult','Compact',21,'Row',0.0010203199712,1,1,1,83815,46371,800,0.00198399997316,3.03492499981,7.38347300002,0.308689000085,10.7270869999);
INSERT INTO "Packing" VALUES('Adult','Compact',22,'Row',0.000978267296324,1,1,1,83829,46380,800,0.00199400004931,3.02481399989,8.15000999998,0.434675999917,11.6094999998);
INSERT INTO "Packing" VALUES('Adult','Compact',23,'Row',0.00110087003001,1,1,1,83716,46382,800,0.00199849996716,3.46107399999,9.75110400002,0.323105999967,13.535284);
INSERT INTO "Packing" VALUES('Adult','Compact',24,'Row',0.000982714530956,1,1,1,83695,46338,800,0.00198299996555,2.81938900007,8.18325200002,0.316203000024,11.3188440001);
INSERT INTO "Packing" VALUES('Adult','Compact',25,'Row',0.00135734425717,1,1,1,83830,46415,800,0.0022689999314,3.00255300011,8.61354000005,0.310943000019,11.9270360002);
INSERT INTO "Packing" VALUES('Adult','Compact',26,'Row',0.0010171109176,1,1,1,83786,46383,800,0.00197400001343,2.84122000006,6.93440899998,0.325160000008,10.100789);
INSERT INTO "Packing" VALUES('Adult','Compact',27,'Row',0.0012079128496,1,1,1,83870,46418,800,0.00200400012545,2.65829699999,8.55442900001,0.488746999996,11.701473);
INSERT INTO "Packing" VALUES('Adult','Compact',28,'Row',0.00123208875976,1,1,1,83676,46385,800,0.00197400001343,2.74179300014,7.34013099992,0.504936999874,10.5868609999);
INSERT INTO "Packing" VALUES('Adult','Compact',29,'Row',0.00110786780168,1,1,1,83752,46372,800,0.00199850008357,4.05444699991,8.17795199994,0.361298000207,12.5936970001);
INSERT INTO "Packing" VALUES('Adult','Compact',30,'Row',0.00107829373742,1,1,1,83749,46455,800,0.00200350000523,3.02475500014,8.042869,0.434696000069,11.5023200002);
INSERT INTO "Packing" VALUES('Bank','Compact',1,'Column',1.18876626467e-05,1,58,1,4860346,46348,464,0.00208900007419,159.687347,31.1561189999,0.616185999941,191.459652);
INSERT INTO "Packing" VALUES('Bank','Compact',1,'Column',5.69543632594e-05,16,58,1,4859920,46342,7424,0.00222900009248,157.077399,31.6306389999,0.345638999948,189.053677);
INSERT INTO "Packing" VALUES('Bank','Compact',1,'Column',7.66983282805e-05,128,58,1,4860889,46391,59392,0.00310600013472,163.743741,39.5775860001,0.361028000014,203.682355);
INSERT INTO "Packing" VALUES('Bank','Compact',1,'Column',0.000127343528058,512,58,1,4860051,46464,237568,0.00651699991431,194.714466,38.465167,0.496702000033,233.676335);
INSERT INTO "Packing" VALUES('Bank','Compact',1,'Column',0.000119051741785,2048,58,1,4859977,46346,950272,0.0280819999753,209.509829,31.078823,0.499637999805,241.08829);
INSERT INTO "Packing" VALUES('Bank','Compact',2,'Column',5.66764037213e-06,1,58,1,4860500,46441,464,0.00212399999145,166.042346,34.9586059998,0.461045000004,201.461997);
INSERT INTO "Packing" VALUES('Bank','Compact',2,'Column',5.41304126989e-05,16,58,1,4859673,46394,7424,0.00232950004283,183.965316,35.7765620002,0.54248799989,220.284366);
INSERT INTO "Packing" VALUES('Bank','Compact',2,'Column',7.6578401039e-05,128,58,1,4859812,46408,59392,0.00317100004759,227.290351,39.172947,0.372879999923,266.836178);
INSERT INTO "Packing" VALUES('Bank','Compact',2,'Column',0.000121863686921,512,58,1,4860416,46389,237568,0.0067679999629,228.587474,37.29351,0.41575000016,266.296734);
INSERT INTO "Packing" VALUES('Bank','Compact',2,'Column',0.000123095626313,2048,58,1,4860198,46396,950272,0.0310285000596,216.787345,39.8910749999,0.588413999882,257.266834);
INSERT INTO "Packing" VALUES('Bank','Compact',3,'Column',5.13903955746e-06,1,58,1,4859914,46413,464,0.00205400004052,214.760804,33.3506290002,0.404819999821,248.516253);
INSERT INTO "Packing" VALUES('Bank','Compact',3,'Column',6.76812533928e-05,16,58,1,4860306,46399,7424,0.00230449996889,251.786611,48.990243,0.364545000019,301.141399);
INSERT INTO "Packing" VALUES('Bank','Compact',3,'Column',7.57880915865e-05,128,58,1,4860427,46372,59392,0.00309549993835,202.154642,44.328124,0.55181500013,247.034581);
INSERT INTO "Packing" VALUES('Bank','Compact',3,'Column',0.00012441933629,512,58,1,4860115,46354,237568,0.00676750007551,214.640117,46.5052800002,0.494147999911,261.639545);
INSERT INTO "Packing" VALUES('Bank','Compact',3,'Column',0.000122161244866,2048,58,1,4860107,46336,950272,0.031148500042,232.386577,36.5041180002,0.574960000115,269.465655);
INSERT INTO "Packing" VALUES('Bank','Compact',1,'Row',0.000402560644695,1,1,1,83752,46363,464,0.00209399999585,5.66727700015,10.7022879999,0.412264000159,16.7818290002);
INSERT INTO "Packing" VALUES('Bank','Compact',2,'Row',0.00042172755425,1,1,1,83813,46346,464,0.00209899991751,5.28782500001,9.76086100005,0.448142000008,15.4968280001);
INSERT INTO "Packing" VALUES('Bank','Compact',3,'Row',0.000396091708033,1,1,1,83744,46442,464,0.00212900002953,2.88931300002,8.27995100012,0.405131000094,11.5743950002);
INSERT INTO "Packing" VALUES('Bank','Compact',4,'Row',0.000421357466459,1,1,1,83758,46392,464,0.00209399999585,3.05531500001,10.194375,0.387528000167,13.6372180001);
INSERT INTO "Packing" VALUES('Bank','Compact',5,'Row',0.000428768670003,1,1,1,83799,46373,464,0.00209850003012,3.94787999988,8.25760000013,0.415589999873,12.6210699999);
INSERT INTO "Packing" VALUES('Bank','Compact',6,'Row',0.000428880551639,1,1,1,83803,46397,464,0.00207400007639,3.41412799992,8.49712900002,0.465424000053,12.376681);
INSERT INTO "Packing" VALUES('Bank','Compact',7,'Row',0.000412250006416,1,1,1,83783,46360,464,0.00205899996217,3.72179599991,8.35369000002,0.430286999792,12.5057729997);
INSERT INTO "Packing" VALUES('Bank','Compact',8,'Row',0.00036050391033,1,1,1,83831,46439,464,0.00208849995397,2.91653400008,8.36728499993,0.515487999888,11.7993069999);
INSERT INTO "Packing" VALUES('Bank','Compact',9,'Row',0.000439616667858,1,1,1,83725,46323,464,0.00208400003612,3.82804500009,9.75685400004,0.393427999923,13.978327);
INSERT INTO "Packing" VALUES('Bank','Compact',10,'Row',0.000387185220459,1,1,1,83772,46419,464,0.00205899996217,3.27044799994,10.382979,0.491031999933,14.1444589999);
INSERT INTO "Packing" VALUES('Bank','Compact',11,'Row',0.000370147775501,1,1,1,83781,46326,464,0.00207399984356,3.32712499984,9.37948499992,0.399260000093,13.1058699999);
INSERT INTO "Packing" VALUES('Bank','Compact',12,'Row',0.000380155657792,1,1,1,83745,46368,464,0.00207399995998,3.63818000001,9.73365999991,0.565490999958,13.9373309999);
INSERT INTO "Packing" VALUES('Bank','Compact',13,'Row',0.00040288666774,1,1,1,83760,46349,464,0.00210399995558,3.36144899996,15.8640969999,0.521188000217,19.746734);
INSERT INTO "Packing" VALUES('Bank','Compact',14,'Row',0.000386457501491,1,1,1,83868,46356,464,0.00276549998671,3.85299200006,14.0897809998,0.567604999989,18.5103779999);
INSERT INTO "Packing" VALUES('Bank','Compact',15,'Row',0.000435171903802,1,1,1,83850,46451,464,0.00208849995397,4.68257900001,14.151572,0.668945000041,19.5030960001);
INSERT INTO "Packing" VALUES('Bank','Compact',16,'Row',0.000393041287192,1,1,1,83906,46336,464,0.00205899996217,3.46221799986,8.38155200006,0.487665999914,12.3314359998);
INSERT INTO "Packing" VALUES('Bank','Compact',17,'Row',0.000389344571016,1,1,1,83767,46399,464,0.00207399995998,3.17321699997,8.91449199989,0.463719999883,12.5514289998);
INSERT INTO "Packing" VALUES('Bank','Compact',18,'Row',0.000389352211373,1,1,1,83848,46361,464,0.00208399991971,5.55725100008,9.352434,0.40622200002,15.3159070001);
INSERT INTO "Packing" VALUES('Bank','Compact',19,'Row',0.000433971184811,1,1,1,83777,46351,464,0.00208400003612,4.15384699986,9.25578300003,0.385112999938,13.7947429998);
INSERT INTO "Packing" VALUES('Bank','Compact',20,'Row',0.000393686547633,1,1,1,83809,46349,464,0.00207899999805,3.18957699998,10.4989770001,0.380664000055,14.0692180002);
INSERT INTO "Packing" VALUES('Bank','Compact',21,'Row',0.000389811798853,1,1,1,83742,46332,464,0.00209399999585,3.68277200009,11.9061179999,0.588775000069,16.1776650001);
INSERT INTO "Packing" VALUES('Bank','Compact',22,'Row',0.000391824723664,1,1,1,83807,46409,464,0.00207899999805,4.45961999986,10.4077049999,0.407845000038,15.2751699998);
INSERT INTO "Packing" VALUES('Bank','Compact',23,'Row',0.000371010335986,1,1,1,83846,46374,464,0.00206850003451,3.79862000002,10.3317720001,0.431049000006,14.5614410001);
INSERT INTO "Packing" VALUES('Bank','Compact',24,'Row',0.000417395332994,1,1,1,83824,46578,464,0.00207899999805,3.94892199989,8.98504499998,0.379121999955,13.3130889998);
INSERT INTO "Packing" VALUES('Bank','Compact',25,'Row',0.000382295501867,1,1,1,83879,46486,464,0.00209399999585,2.82996100001,8.31992699997,0.389059999958,11.5389479999);
INSERT INTO "Packing" VALUES('Bank','Compact',26,'Row',0.000398335905918,1,1,1,83805,46392,464,0.00207399995998,2.85730299982,8.82869200013,0.45121700014,12.1372120001);
INSERT INTO "Packing" VALUES('Bank','Compact',27,'Row',0.000368370103061,1,1,1,83834,46384,464,0.00214899983257,3.264677,9.23839000007,0.383188999956,12.886256);
INSERT INTO "Packing" VALUES('Bank','Compact',28,'Row',0.000383902437691,1,1,1,83801,46362,464,0.00206900003832,3.09699300001,8.42186699994,0.796224000165,12.3150840001);
INSERT INTO "Packing" VALUES('Bank','Compact',29,'Row',0.000393769794576,1,1,1,83818,46396,464,0.00209349999204,3.20922299987,8.85192499985,0.836730999872,12.8978789996);
INSERT INTO "Packing" VALUES('Bank','Compact',30,'Row',0.000397274468569,1,1,1,83749,46319,464,0.00205450004432,3.586993,9.58225600002,0.469311000081,13.6385600001);
CREATE TABLE "Quantization" (
"dataset" TEXT,
  "fractional_bits" INTEGER,
  "threshold" REAL,
  "n" INTEGER,
  "flips" INTEGER,
  "certified" INTEGER,
  "certified_flips" INTEGER,
  "max_abs_error" REAL,
  "mean_abs_error" REAL,
  "max_bound" REAL,
  "mean_bound" REAL,
  "accuracy" REAL
);
INSERT INTO "Quantization" VALUES('Adult',4,0.05,16281,131,15364,0,0.233641328556,0.0618225653444,0.380266852087,0.209551226009,0.618696640256);
INSERT INTO "Quantization" VALUES('Adult',4,0.1,16281,114,15413,0,0.233641328556,0.0618225653444,0.380266852087,0.209551226009,0.702659541797);
INSERT INTO "Quantization" VALUES('Adult',4,0.15,16281,155,15368,0,0.233641328556,0.0618225653444,0.380266852087,0.209551226009,0.750445304342);
INSERT INTO "Quantization" VALUES('Adult',4,0.2,16281,165,15284,0,0.233641328556,0.0618225653444,0.380266852087,0.209551226009,0.78391990664);
INSERT INTO "Quantization" VALUES('Adult',4,0.5,16281,193,15476,0,0.233641328556,0.0618225653444,0.380266852087,0.209551226009,0.853018856336);
INSERT INTO "Quantization" VALUES('Adult',4,0.8,16281,59,15880,0,0.233641328556,0.0618225653444,0.380266852087,0.209551226009,0.822308212026);
INSERT INTO "Quantization" VALUES('Adult',8,0.05,16281,10,16213,0,0.0169429618744,0.00435722887125,0.0238426114136,0.0150449562434,0.626374301333);
INSERT INTO "Quantization" VALUES('Adult',8,0.1,16281,10,16211,0,0.0169429618744,0.00435722887125,0.0238426114136,0.0150449562434,0.708433142927);
INSERT INTO "Quantization" VALUES('Adult',8,0.15,16281,7,16213,0,0.0169429618744,0.00435722887125,0.0238426114136,0.0150449562434,0.757447331245);
INSERT INTO "Quantization" VALUES('Adult',8,0.2,16281,7,16208,0,0.0169429618744,0.00435722887125,0.0238426114136,0.0150449562434,0.789324980038);
INSERT INTO "Quantization" VALUES('Adult',8,0.5,16281,8,16213,0,0.0169429618744,0.00435722887125,0.0238426114136,0.0150449562434,0.851851851852);
INSERT INTO "Quantization" VALUES('Adult',8,0.8,16281,3,16251,0,0.0169429618744,0.00435722887125,0.0238426114136,0.0150449562434,0.820465573368);
INSERT INTO "Quantization" VALUES('Adult',12,0.05,16281,0,16279,0,0.00124416269982,0.000202453809208,0.00176315120251,0.000740058956189,0.625882931024);
INSERT INTO "Quantization" VALUES('Adult',12,0.1,16281,0,16276,0,0.00124416269982,0.000202453809208,0.00176315120251,0.000740058956189,0.707941772618);
INSERT INTO "Quantization" VALUES('Adult',12,0.15,16281,0,16280,0,0.00124416269982,0.000202453809208,0.00176315120251,0.000740058956189,0.757385909956);
INSERT INTO "Quantization" VALUES('Adult',12,0.2,16281,0,16279,0,0.00124416269982,0.000202453809208,0.00176315120251,0.000740058956189,0.789140716172);
INSERT INTO "Quantization" VALUES('Adult',12,0.5,16281,0,16272,0,0.00124416269982,0.000202453809208,0.00176315120251,0.000740058956189,0.851974694429);
INSERT INTO "Quantization" VALUES('Adult',12,0.8,16281,0,16280,0,0.00124416269982,0.000202453809208,0.00176315120251,0.000740058956189,0.820526994656);
INSERT INTO "Quantization" VALUES('Bank',4,0.05,8238,491,5445,0,0.331047412598,0.124366620008,0.862369636087,0.530985982145,0.678926924011);
INSERT INTO "Quantization" VALUES('Bank',4,0.1,8238,34,7434,0,0.331047412598,0.124366620008,0.862369636087,0.530985982145,0.696406894877);
INSERT INTO "Quantization" VALUES('Bank',4,0.15,8238,3,7969,0,0.331047412598,0.124366620008,0.862369636087,0.530985982145,0.69240106822);
INSERT INTO "Quantization" VALUES('Bank',4,0.2,8238,0,8160,0,0.331047412598,0.124366620008,0.862369636087,0.530985982145,0.691794124788);
INSERT INTO "Quantization" VALUES('Bank',4,0.5,8238,0,8238,0,0.331047412598,0.124366620008,0.862369636087,0.530985982145,0.691672736101);
INSERT INTO "Quantization" VALUES('Bank',4,0.8,8238,0,8238,0,0.331047412598,0.124366620008,0.862369636087,0.530985982145,0.691672736101);
INSERT INTO "Quantization" VALUES('Bank',8,0.05,8238,20,7992,0,0.0467099035473,0.0131301953224,0.0750880479291,0.0425206460026,0.699198834669);
INSERT INTO "Quantization" VALUES('Bank',8,0.1,8238,7,8185,0,0.0467099035473,0.0131301953224,0.0750880479291,0.0425206460026,0.695557174071);
INSERT INTO "Quantization" VALUES('Bank',8,0.15,8238,2,8231,0,0.0467099035473,0.0131301953224,0.0750880479291,0.0425206460026,0.692279679534);
INSERT INTO "Quantization" VALUES('Bank',8,0.2,8238,0,8238,0,0.0467099035473,0.0131301953224,0.0750880479291,0.0425206460026,0.691794124788);
INSERT INTO "Quantization" VALUES('Bank',8,0.5,8238,0,8238,0,0.0467099035473,0.0131301953224,0.0750880479291,0.0425206460026,0.691672736101);
INSERT INTO "Quantization" VALUES('Bank',8,0.8,8238,0,8238,0,0.0467099035473,0.0131301953224,0.0750880479291,0.0425206460026,0.691672736101);
INSERT INTO "Quantization" VALUES('Bank',12,0.05,8238,2,8223,0,0.00216799885935,0.000478698941399,0.00493345570654,0.00333713424261,0.699198834669);
INSERT INTO "Quantization" VALUES('Bank',12,0.1,8238,0,8236,0,0.00216799885935,0.000478698941399,0.00493345570654,0.00333713424261,0.694950230639);
INSERT INTO "Quantization" VALUES('Bank',12,0.15,8238,0,8237,0,0.00216799885935,0.000478698941399,0.00493345570654,0.00333713424261,0.692279679534);
INSERT INTO "Quantization" VALUES('Bank',12,0.2,8238,0,8238,0,0.00216799885935,0.000478698941399,0.00493345570654,0.00333713424261,0.691794124788);
INSERT INTO "Quantization" VALUES('Bank',12,0.5,8238,0,8238,0,0.00216799885935,0.000478698941399,0.00493345570654,0.00333713424261,0.691672736101);
INSERT INTO "Quantization" VALUES('Bank',12,0.8,8238,0,8238,0,0.00216799885935,0.000478698941399,0.00493345570654,0.00333713424261,0.691672736101);
CREATE TABLE "Sources" (
"dataset" TEXT,
  "source" TEXT,
  "url" TEXT,
  "doi" TEXT,
  "licence" TEXT,
  "archive" TEXT,
  "sha256" TEXT,
  "records" INTEGER
);
INSERT INTO "Sources" VALUES('Adult','UCI Machine Learning Repository','https://archive.ics.uci.edu/dataset/2/adult','10.24432/C5XW20','CC BY 4.0','Adult.zip','7537312dd56c2b98035880805ce99e68183a30ee468aa5329d6df0fbb3cc21bb',48842);
INSERT INTO "Sources" VALUES('Bank Marketing','UCI Machine Learning Repository','https://archive.ics.uci.edu/dataset/222/bank+marketing','10.24432/C5K306','CC BY 4.0','Bank Marketing.zip','e0bf5f5de5b846e2f18e9d90606637267d46dfa260e0f17bb12e605db5efbeb4',41188);
CREATE TABLE "Subgroup Agreement" (
"dataset" TEXT,
  "configuration" TEXT,
  "trial" INTEGER,
  "quantized" INTEGER,
  "threshold" REAL,
  "group" TEXT,
  "value" TEXT,
  "n" INTEGER,
  "base_positive" INTEGER,
  "encrypted_positive" INTEGER,
  "flips" INTEGER,
  "deferred" INTEGER,
  "accepted_flips" INTEGER,
  "base_accuracy" REAL,
  "encrypted_accuracy" REAL
);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.05,'sex','Female',5421,2194,2194,4,985,0,0.695259177274,0.695259177274);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.05,'sex','Male',10860,7595,7598,5,1101,0,0.591252302026,0.590976058932);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.05,'race','Amer-Indian-Eskimo',159,72,72,0,20,0,0.666666666667,0.666666666667);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.05,'race','Asian-Pac-Islander',480,295,295,0,70,0,0.641666666667,0.641666666667);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.05,'race','Black',1561,647,646,1,240,0,0.689942344651,0.690582959641);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.05,'race','Other',135,60,60,0,21,0,0.725925925926,0.725925925926);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.05,'race','White',13946,8715,8719,8,1735,0,0.616735981643,0.61644916105);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.1,'sex','Female',5421,1532,1539,7,804,0,0.802250507286,0.801328168235);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.1,'sex','Male',10860,6711,6725,14,1265,0,0.660865561694,0.659760589319);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.1,'race','Amer-Indian-Eskimo',159,63,63,0,16,0,0.723270440252,0.723270440252);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.1,'race','Asian-Pac-Islander',480,245,245,0,68,0,0.733333333333,0.733333333333);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.1,'race','Black',1561,477,478,1,203,0,0.795003203075,0.794362588085);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.1,'race','Other',135,44,44,0,17,0,0.844444444444,0.844444444444);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.1,'race','White',13946,7414,7434,20,1765,0,0.695826760361,0.694679477987);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.15,'sex','Female',5421,1151,1163,12,651,0,0.859988931931,0.858513189448);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.15,'sex','Male',10860,6041,6066,25,1582,0,0.706169429098,0.704051565378);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.15,'race','Amer-Indian-Eskimo',159,54,54,0,18,0,0.779874213836,0.779874213836);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.15,'race','Asian-Pac-Islander',480,211,211,0,69,0,0.770833333333,0.770833333333);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.15,'race','Black',1561,389,391,2,160,0,0.844971172325,0.843689942345);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.15,'race','Other',135,35,35,0,15,0,0.896296296296,0.896296296296);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.15,'race','White',13946,6503,6538,35,1971,0,0.745518428223,0.743438978919);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.2,'sex','Female',5421,960,970,10,518,0,0.884154215089,0.883416343848);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.2,'sex','Male',10860,5387,5435,48,1865,0,0.741712707182,0.739134438306);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.2,'race','Amer-Indian-Eskimo',159,45,46,1,24,0,0.836477987421,0.830188679245);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.2,'race','Asian-Pac-Islander',480,186,187,1,63,0,0.789583333333,0.791666666667);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.2,'race','Black',1561,334,336,2,160,0,0.866111467008,0.864830237028);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.2,'race','Other',135,29,29,0,13,0,0.925925925926,0.925925925926);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.2,'race','White',13946,5753,5807,54,2123,0,0.778646206798,0.776495052345);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.5,'sex','Female',5421,421,434,13,269,0,0.928610957388,0.928057553957);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.5,'sex','Male',10860,2663,2745,82,1543,0,0.813720073665,0.813720073665);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.5,'race','Amer-Indian-Eskimo',159,14,16,2,13,0,0.918238993711,0.918238993711);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.5,'race','Asian-Pac-Islander',480,113,115,2,52,0,0.8375,0.8375);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.5,'race','Black',1561,134,138,4,95,0,0.909673286355,0.908392056374);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.5,'race','Other',135,13,13,0,4,0,0.881481481481,0.881481481481);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.5,'race','White',13946,2810,2897,87,1648,0,0.844973469095,0.844901763947);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.8,'sex','Female',5421,159,166,7,116,0,0.916067146283,0.916620549714);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.8,'sex','Male',10860,979,1024,45,788,0,0.772836095764,0.775138121547);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.8,'race','Amer-Indian-Eskimo',159,2,2,0,3,0,0.893081761006,0.893081761006);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.8,'race','Asian-Pac-Islander',480,46,47,1,35,0,0.79375,0.795833333333);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.8,'race','Black',1561,48,50,2,32,0,0.909673286355,0.910954516336);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.8,'race','Other',135,7,7,0,5,0,0.851851851852,0.851851851852);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',1,0,0.8,'race','White',13946,1035,1084,49,829,0,0.810339882404,0.812132511114);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.05,'sex','Female',5421,2194,2192,10,982,0,0.695259177274,0.694521306032);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.05,'sex','Male',10860,7595,7595,6,1105,0,0.591252302026,0.591252302026);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.05,'race','Amer-Indian-Eskimo',159,72,72,0,20,0,0.666666666667,0.666666666667);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.05,'race','Asian-Pac-Islander',480,295,294,1,69,0,0.641666666667,0.639583333333);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.05,'race','Black',1561,647,646,1,239,0,0.689942344651,0.690582959641);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.05,'race','Other',135,60,60,0,21,0,0.725925925926,0.725925925926);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.05,'race','White',13946,8715,8715,14,1738,0,0.616735981643,0.61644916105);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.1,'sex','Female',5421,1532,1538,6,804,0,0.802250507286,0.801512636045);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.1,'sex','Male',10860,6711,6724,15,1272,0,0.660865561694,0.65985267035);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.1,'race','Amer-Indian-Eskimo',159,63,63,0,16,0,0.723270440252,0.723270440252);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.1,'race','Asian-Pac-Islander',480,245,245,0,69,0,0.733333333333,0.733333333333);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.1,'race','Black',1561,477,478,1,204,0,0.795003203075,0.794362588085);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.1,'race','Other',135,44,44,0,17,0,0.844444444444,0.844444444444);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.1,'race','White',13946,7414,7432,20,1770,0,0.695826760361,0.694822888283);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.15,'sex','Female',5421,1151,1161,10,661,0,0.859988931931,0.858513189448);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.15,'sex','Male',10860,6041,6075,34,1590,0,0.706169429098,0.703406998158);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.15,'race','Amer-Indian-Eskimo',159,54,54,0,18,0,0.779874213836,0.779874213836);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.15,'race','Asian-Pac-Islander',480,211,211,0,69,0,0.770833333333,0.770833333333);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.15,'race','Black',1561,389,393,4,165,0,0.844971172325,0.842408712364);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.15,'race','Other',135,35,35,0,16,0,0.896296296296,0.896296296296);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.15,'race','White',13946,6503,6543,40,1983,0,0.745518428223,0.743080453177);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.2,'sex','Female',5421,960,973,13,515,0,0.884154215089,0.882862940417);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.2,'sex','Male',10860,5387,5440,53,1861,0,0.741712707182,0.739042357274);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.2,'race','Amer-Indian-Eskimo',159,45,46,1,24,0,0.836477987421,0.830188679245);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.2,'race','Asian-Pac-Islander',480,186,188,2,62,0,0.789583333333,0.789583333333);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.2,'race','Black',1561,334,336,2,160,0,0.866111467008,0.864830237028);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.2,'race','Other',135,29,29,0,13,0,0.925925925926,0.925925925926);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.2,'race','White',13946,5753,5814,61,2117,0,0.778646206798,0.776279936899);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.5,'sex','Female',5421,421,434,13,267,0,0.928610957388,0.928426489578);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.5,'sex','Male',10860,2663,2747,84,1545,0,0.813720073665,0.814825046041);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.5,'race','Amer-Indian-Eskimo',159,14,16,2,13,0,0.918238993711,0.918238993711);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.5,'race','Asian-Pac-Islander',480,113,116,3,50,0,0.8375,0.839583333333);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.5,'race','Black',1561,134,139,5,95,0,0.909673286355,0.909032671365);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.5,'race','Other',135,13,14,1,4,0,0.881481481481,0.888888888889);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.5,'race','White',13946,2810,2896,86,1650,0,0.844973469095,0.845690520579);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.8,'sex','Female',5421,159,168,9,117,0,0.916067146283,0.916989485335);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.8,'sex','Male',10860,979,1024,45,792,0,0.772836095764,0.775138121547);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.8,'race','Amer-Indian-Eskimo',159,2,2,0,3,0,0.893081761006,0.893081761006);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.8,'race','Asian-Pac-Islander',480,46,48,2,35,0,0.79375,0.797916666667);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.8,'race','Black',1561,48,50,2,32,0,0.909673286355,0.910954516336);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.8,'race','Other',135,7,7,0,5,0,0.851851851852,0.851851851852);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact-low',2,0,0.8,'race','White',13946,1035,1085,50,834,0,0.810339882404,0.812204216263);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.05,'sex','Female',5421,2194,2194,0,6,0,0.695259177274,0.695259177274);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.05,'sex','Male',10860,7595,7595,0,5,0,0.591252302026,0.591252302026);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.05,'race','Amer-Indian-Eskimo',159,72,72,0,0,0,0.666666666667,0.666666666667);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.05,'race','Asian-Pac-Islander',480,295,295,0,2,0,0.641666666667,0.641666666667);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.05,'race','Black',1561,647,647,0,2,0,0.689942344651,0.689942344651);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.05,'race','Other',135,60,60,0,0,0,0.725925925926,0.725925925926);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.05,'race','White',13946,8715,8715,0,7,0,0.616735981643,0.616735981643);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.1,'sex','Female',5421,1532,1532,0,1,0,0.802250507286,0.802250507286);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.1,'sex','Male',10860,6711,6711,0,5,0,0.660865561694,0.660865561694);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.1,'race','Amer-Indian-Eskimo',159,63,63,0,0,0,0.723270440252,0.723270440252);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.1,'race','Asian-Pac-Islander',480,245,245,0,0,0,0.733333333333,0.733333333333);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.1,'race','Black',1561,477,477,0,1,0,0.795003203075,0.795003203075);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.1,'race','Other',135,44,44,0,0,0,0.844444444444,0.844444444444);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.1,'race','White',13946,7414,7414,0,5,0,0.695826760361,0.695826760361);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.15,'sex','Female',5421,1151,1151,0,1,0,0.859988931931,0.859988931931);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.15,'sex','Male',10860,6041,6041,0,1,0,0.706169429098,0.706169429098);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.15,'race','Amer-Indian-Eskimo',159,54,54,0,0,0,0.779874213836,0.779874213836);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.15,'race','Asian-Pac-Islander',480,211,211,0,1,0,0.770833333333,0.770833333333);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.15,'race','Black',1561,389,389,0,0,0,0.844971172325,0.844971172325);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.15,'race','Other',135,35,35,0,0,0,0.896296296296,0.896296296296);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.15,'race','White',13946,6503,6503,0,1,0,0.745518428223,0.745518428223);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.2,'sex','Female',5421,960,960,0,0,0,0.884154215089,0.884154215089);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.2,'sex','Male',10860,5387,5387,0,4,0,0.741712707182,0.741712707182);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.2,'race','Amer-Indian-Eskimo',159,45,45,0,0,0,0.836477987421,0.836477987421);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.2,'race','Asian-Pac-Islander',480,186,186,0,0,0,0.789583333333,0.789583333333);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.2,'race','Black',1561,334,334,0,0,0,0.866111467008,0.866111467008);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.2,'race','Other',135,29,29,0,0,0,0.925925925926,0.925925925926);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.2,'race','White',13946,5753,5753,0,4,0,0.778646206798,0.778646206798);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.5,'sex','Female',5421,421,421,0,0,0,0.928610957388,0.928610957388);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.5,'sex','Male',10860,2663,2663,0,10,0,0.813720073665,0.813720073665);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.5,'race','Amer-Indian-Eskimo',159,14,14,0,0,0,0.918238993711,0.918238993711);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.5,'race','Asian-Pac-Islander',480,113,113,0,0,0,0.8375,0.8375);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.5,'race','Black',1561,134,134,0,0,0,0.909673286355,0.909673286355);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.5,'race','Other',135,13,13,0,0,0,0.881481481481,0.881481481481);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.5,'race','White',13946,2810,2810,0,10,0,0.844973469095,0.844973469095);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.8,'sex','Female',5421,159,159,0,1,0,0.916067146283,0.916067146283);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.8,'sex','Male',10860,979,980,1,4,0,0.772836095764,0.772744014733);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.8,'race','Amer-Indian-Eskimo',159,2,2,0,0,0,0.893081761006,0.893081761006);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.8,'race','Asian-Pac-Islander',480,46,46,0,0,0,0.79375,0.79375);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.8,'race','Black',1561,48,48,0,0,0,0.909673286355,0.909673286355);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.8,'race','Other',135,7,7,0,0,0,0.851851851852,0.851851851852);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',1,0,0.8,'race','White',13946,1035,1036,1,5,0,0.810339882404,0.810268177255);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.05,'sex','Female',5421,2194,2194,0,6,0,0.695259177274,0.695259177274);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.05,'sex','Male',10860,7595,7595,0,5,0,0.591252302026,0.591252302026);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.05,'race','Amer-Indian-Eskimo',159,72,72,0,0,0,0.666666666667,0.666666666667);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.05,'race','Asian-Pac-Islander',480,295,295,0,2,0,0.641666666667,0.641666666667);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.05,'race','Black',1561,647,647,0,2,0,0.689942344651,0.689942344651);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.05,'race','Other',135,60,60,0,0,0,0.725925925926,0.725925925926);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.05,'race','White',13946,8715,8715,0,7,0,0.616735981643,0.616735981643);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.1,'sex','Female',5421,1532,1532,0,1,0,0.802250507286,0.802250507286);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.1,'sex','Male',10860,6711,6711,0,5,0,0.660865561694,0.660865561694);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.1,'race','Amer-Indian-Eskimo',159,63,63,0,0,0,0.723270440252,0.723270440252);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.1,'race','Asian-Pac-Islander',480,245,245,0,0,0,0.733333333333,0.733333333333);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.1,'race','Black',1561,477,477,0,1,0,0.795003203075,0.795003203075);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.1,'race','Other',135,44,44,0,0,0,0.844444444444,0.844444444444);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.1,'race','White',13946,7414,7414,0,5,0,0.695826760361,0.695826760361);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.15,'sex','Female',5421,1151,1151,0,1,0,0.859988931931,0.859988931931);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.15,'sex','Male',10860,6041,6041,0,1,0,0.706169429098,0.706169429098);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.15,'race','Amer-Indian-Eskimo',159,54,54,0,0,0,0.779874213836,0.779874213836);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.15,'race','Asian-Pac-Islander',480,211,211,0,1,0,0.770833333333,0.770833333333);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.15,'race','Black',1561,389,389,0,0,0,0.844971172325,0.844971172325);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.15,'race','Other',135,35,35,0,0,0,0.896296296296,0.896296296296);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.15,'race','White',13946,6503,6503,0,1,0,0.745518428223,0.745518428223);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.2,'sex','Female',5421,960,960,0,0,0,0.884154215089,0.884154215089);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.2,'sex','Male',10860,5387,5387,0,4,0,0.741712707182,0.741712707182);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.2,'race','Amer-Indian-Eskimo',159,45,45,0,0,0,0.836477987421,0.836477987421);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.2,'race','Asian-Pac-Islander',480,186,186,0,0,0,0.789583333333,0.789583333333);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.2,'race','Black',1561,334,334,0,0,0,0.866111467008,0.866111467008);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.2,'race','Other',135,29,29,0,0,0,0.925925925926,0.925925925926);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.2,'race','White',13946,5753,5753,0,4,0,0.778646206798,0.778646206798);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.5,'sex','Female',5421,421,421,0,0,0,0.928610957388,0.928610957388);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.5,'sex','Male',10860,2663,2663,0,10,0,0.813720073665,0.813720073665);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.5,'race','Amer-Indian-Eskimo',159,14,14,0,0,0,0.918238993711,0.918238993711);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.5,'race','Asian-Pac-Islander',480,113,113,0,0,0,0.8375,0.8375);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.5,'race','Black',1561,134,134,0,0,0,0.909673286355,0.909673286355);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.5,'race','Other',135,13,13,0,0,0,0.881481481481,0.881481481481);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.5,'race','White',13946,2810,2810,0,10,0,0.844973469095,0.844973469095);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.8,'sex','Female',5421,159,159,0,1,0,0.916067146283,0.916067146283);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.8,'sex','Male',10860,979,980,1,4,0,0.772836095764,0.772744014733);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.8,'race','Amer-Indian-Eskimo',159,2,2,0,0,0,0.893081761006,0.893081761006);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.8,'race','Asian-Pac-Islander',480,46,46,0,0,0,0.79375,0.79375);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.8,'race','Black',1561,48,48,0,0,0,0.909673286355,0.909673286355);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.8,'race','Other',135,7,7,0,0,0,0.851851851852,0.851851851852);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Compact',2,0,0.8,'race','White',13946,1035,1036,1,5,0,0.810339882404,0.810268177255);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.05,'sex','Female',5421,2194,2194,0,0,0,0.695259177274,0.695259177274);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.05,'sex','Male',10860,7595,7595,0,0,0,0.591252302026,0.591252302026);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.05,'race','Amer-Indian-Eskimo',159,72,72,0,0,0,0.666666666667,0.666666666667);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.05,'race','Asian-Pac-Islander',480,295,295,0,0,0,0.641666666667,0.641666666667);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.05,'race','Black',1561,647,647,0,0,0,0.689942344651,0.689942344651);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.05,'race','Other',135,60,60,0,0,0,0.725925925926,0.725925925926);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.05,'race','White',13946,8715,8715,0,0,0,0.616735981643,0.616735981643);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.1,'sex','Female',5421,1532,1532,0,0,0,0.802250507286,0.802250507286);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.1,'sex','Male',10860,6711,6711,0,0,0,0.660865561694,0.660865561694);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.1,'race','Amer-Indian-Eskimo',159,63,63,0,0,0,0.723270440252,0.723270440252);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.1,'race','Asian-Pac-Islander',480,245,245,0,0,0,0.733333333333,0.733333333333);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.1,'race','Black',1561,477,477,0,0,0,0.795003203075,0.795003203075);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.1,'race','Other',135,44,44,0,0,0,0.844444444444,0.844444444444);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.1,'race','White',13946,7414,7414,0,0,0,0.695826760361,0.695826760361);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.15,'sex','Female',5421,1151,1151,0,0,0,0.859988931931,0.859988931931);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.15,'sex','Male',10860,6041,6041,0,0,0,0.706169429098,0.706169429098);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.15,'race','Amer-Indian-Eskimo',159,54,54,0,0,0,0.779874213836,0.779874213836);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.15,'race','Asian-Pac-Islander',480,211,211,0,0,0,0.770833333333,0.770833333333);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.15,'race','Black',1561,389,389,0,0,0,0.844971172325,0.844971172325);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.15,'race','Other',135,35,35,0,0,0,0.896296296296,0.896296296296);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.15,'race','White',13946,6503,6503,0,0,0,0.745518428223,0.745518428223);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.2,'sex','Female',5421,960,960,0,0,0,0.884154215089,0.884154215089);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.2,'sex','Male',10860,5387,5387,0,0,0,0.741712707182,0.741712707182);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.2,'race','Amer-Indian-Eskimo',159,45,45,0,0,0,0.836477987421,0.836477987421);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.2,'race','Asian-Pac-Islander',480,186,186,0,0,0,0.789583333333,0.789583333333);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.2,'race','Black',1561,334,334,0,0,0,0.866111467008,0.866111467008);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.2,'race','Other',135,29,29,0,0,0,0.925925925926,0.925925925926);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.2,'race','White',13946,5753,5753,0,0,0,0.778646206798,0.778646206798);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.5,'sex','Female',5421,421,421,0,0,0,0.928610957388,0.928610957388);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.5,'sex','Male',10860,2663,2663,0,0,0,0.813720073665,0.813720073665);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.5,'race','Amer-Indian-Eskimo',159,14,14,0,0,0,0.918238993711,0.918238993711);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.5,'race','Asian-Pac-Islander',480,113,113,0,0,0,0.8375,0.8375);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.5,'race','Black',1561,134,134,0,0,0,0.909673286355,0.909673286355);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.5,'race','Other',135,13,13,0,0,0,0.881481481481,0.881481481481);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.5,'race','White',13946,2810,2810,0,0,0,0.844973469095,0.844973469095);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.8,'sex','Female',5421,159,159,0,0,0,0.916067146283,0.916067146283);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.8,'sex','Male',10860,979,979,0,1,0,0.772836095764,0.772836095764);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.8,'race','Amer-Indian-Eskimo',159,2,2,0,0,0,0.893081761006,0.893081761006);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.8,'race','Asian-Pac-Islander',480,46,46,0,0,0,0.79375,0.79375);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.8,'race','Black',1561,48,48,0,0,0,0.909673286355,0.909673286355);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.8,'race','Other',135,7,7,0,0,0,0.851851851852,0.851851851852);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,0,0.8,'race','White',13946,1035,1035,0,1,0,0.810339882404,0.810339882404);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.05,'sex','Female',5421,2194,2194,0,0,0,0.695259177274,0.695259177274);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.05,'sex','Male',10860,7595,7595,0,0,0,0.591252302026,0.591252302026);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.05,'race','Amer-Indian-Eskimo',159,72,72,0,0,0,0.666666666667,0.666666666667);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.05,'race','Asian-Pac-Islander',480,295,295,0,0,0,0.641666666667,0.641666666667);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.05,'race','Black',1561,647,647,0,0,0,0.689942344651,0.689942344651);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.05,'race','Other',135,60,60,0,0,0,0.725925925926,0.725925925926);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.05,'race','White',13946,8715,8715,0,0,0,0.616735981643,0.616735981643);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.1,'sex','Female',5421,1532,1532,0,0,0,0.802250507286,0.802250507286);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.1,'sex','Male',10860,6711,6711,0,0,0,0.660865561694,0.660865561694);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.1,'race','Amer-Indian-Eskimo',159,63,63,0,0,0,0.723270440252,0.723270440252);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.1,'race','Asian-Pac-Islander',480,245,245,0,0,0,0.733333333333,0.733333333333);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.1,'race','Black',1561,477,477,0,0,0,0.795003203075,0.795003203075);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.1,'race','Other',135,44,44,0,0,0,0.844444444444,0.844444444444);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.1,'race','White',13946,7414,7414,0,0,0,0.695826760361,0.695826760361);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.15,'sex','Female',5421,1151,1151,0,0,0,0.859988931931,0.859988931931);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.15,'sex','Male',10860,6041,6041,0,0,0,0.706169429098,0.706169429098);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.15,'race','Amer-Indian-Eskimo',159,54,54,0,0,0,0.779874213836,0.779874213836);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.15,'race','Asian-Pac-Islander',480,211,211,0,0,0,0.770833333333,0.770833333333);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.15,'race','Black',1561,389,389,0,0,0,0.844971172325,0.844971172325);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.15,'race','Other',135,35,35,0,0,0,0.896296296296,0.896296296296);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.15,'race','White',13946,6503,6503,0,0,0,0.745518428223,0.745518428223);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.2,'sex','Female',5421,960,960,0,0,0,0.884154215089,0.884154215089);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.2,'sex','Male',10860,5387,5387,0,0,0,0.741712707182,0.741712707182);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.2,'race','Amer-Indian-Eskimo',159,45,45,0,0,0,0.836477987421,0.836477987421);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.2,'race','Asian-Pac-Islander',480,186,186,0,0,0,0.789583333333,0.789583333333);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.2,'race','Black',1561,334,334,0,0,0,0.866111467008,0.866111467008);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.2,'race','Other',135,29,29,0,0,0,0.925925925926,0.925925925926);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.2,'race','White',13946,5753,5753,0,0,0,0.778646206798,0.778646206798);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.5,'sex','Female',5421,421,421,0,0,0,0.928610957388,0.928610957388);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.5,'sex','Male',10860,2663,2663,0,0,0,0.813720073665,0.813720073665);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.5,'race','Amer-Indian-Eskimo',159,14,14,0,0,0,0.918238993711,0.918238993711);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.5,'race','Asian-Pac-Islander',480,113,113,0,0,0,0.8375,0.8375);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.5,'race','Black',1561,134,134,0,0,0,0.909673286355,0.909673286355);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.5,'race','Other',135,13,13,0,0,0,0.881481481481,0.881481481481);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.5,'race','White',13946,2810,2810,0,0,0,0.844973469095,0.844973469095);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.8,'sex','Female',5421,159,159,0,0,0,0.916067146283,0.916067146283);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.8,'sex','Male',10860,979,979,0,1,0,0.772836095764,0.772836095764);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.8,'race','Amer-Indian-Eskimo',159,2,2,0,0,0,0.893081761006,0.893081761006);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.8,'race','Asian-Pac-Islander',480,46,46,0,0,0,0.79375,0.79375);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.8,'race','Black',1561,48,48,0,0,0,0.909673286355,0.909673286355);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.8,'race','Other',135,7,7,0,0,0,0.851851851852,0.851851851852);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',2,0,0.8,'race','White',13946,1035,1035,0,1,0,0.810339882404,0.810339882404);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.05,'sex','Female',5421,2187,2187,0,0,0,0.696181516325,0.696181516325);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.05,'sex','Male',10860,7592,7592,0,0,0,0.59152854512,0.59152854512);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.05,'race','Amer-Indian-Eskimo',159,72,72,0,0,0,0.666666666667,0.666666666667);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.05,'race','Asian-Pac-Islander',480,295,295,0,0,0,0.641666666667,0.641666666667);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.05,'race','Black',1561,644,644,0,0,0,0.691864189622,0.691864189622);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.05,'race','Other',135,60,60,0,0,0,0.725925925926,0.725925925926);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.05,'race','White',13946,8708,8708,0,0,0,0.617094507386,0.617094507386);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.1,'sex','Female',5421,1529,1529,0,0,0,0.802803910718,0.802803910718);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.1,'sex','Male',10860,6706,6706,0,0,0,0.661325966851,0.661325966851);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.1,'race','Amer-Indian-Eskimo',159,63,63,0,0,0,0.723270440252,0.723270440252);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.1,'race','Asian-Pac-Islander',480,245,245,0,0,0,0.733333333333,0.733333333333);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.1,'race','Black',1561,476,476,0,0,0,0.795643818065,0.795643818065);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.1,'race','Other',135,44,44,0,0,0,0.844444444444,0.844444444444);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.1,'race','White',13946,7407,7407,0,0,0,0.6963286964,0.6963286964);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.15,'sex','Female',5421,1151,1151,0,0,0,0.859619996311,0.859619996311);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.15,'sex','Male',10860,6036,6036,0,0,0,0.706445672192,0.706445672192);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.15,'race','Amer-Indian-Eskimo',159,54,54,0,0,0,0.779874213836,0.779874213836);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.15,'race','Asian-Pac-Islander',480,210,210,0,0,0,0.76875,0.76875);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.15,'race','Black',1561,388,388,0,0,0,0.844330557335,0.844330557335);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.15,'race','Other',135,35,35,0,0,0,0.896296296296,0.896296296296);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.15,'race','White',13946,6500,6500,0,0,0,0.745733543668,0.745733543668);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.2,'sex','Female',5421,960,960,0,0,0,0.884154215089,0.884154215089);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.2,'sex','Male',10860,5380,5380,0,0,0,0.741988950276,0.741988950276);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.2,'race','Amer-Indian-Eskimo',159,45,45,0,0,0,0.836477987421,0.836477987421);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.2,'race','Asian-Pac-Islander',480,186,186,0,0,0,0.789583333333,0.789583333333);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.2,'race','Black',1561,334,334,0,0,0,0.866111467008,0.866111467008);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.2,'race','Other',135,29,29,0,0,0,0.925925925926,0.925925925926);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.2,'race','White',13946,5746,5746,0,0,0,0.778861322243,0.778861322243);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.5,'sex','Female',5421,421,421,0,0,0,0.928610957388,0.928610957388);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.5,'sex','Male',10860,2657,2657,0,0,0,0.813535911602,0.813535911602);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.5,'race','Amer-Indian-Eskimo',159,14,14,0,0,0,0.918238993711,0.918238993711);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.5,'race','Asian-Pac-Islander',480,113,113,0,0,0,0.8375,0.8375);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.5,'race','Black',1561,134,134,0,0,0,0.909673286355,0.909673286355);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.5,'race','Other',135,13,13,0,0,0,0.881481481481,0.881481481481);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.5,'race','White',13946,2804,2804,0,0,0,0.844830058798,0.844830058798);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.8,'sex','Female',5421,159,159,0,0,0,0.916067146283,0.916067146283);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.8,'sex','Male',10860,976,976,0,0,0,0.772744014733,0.772744014733);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.8,'race','Amer-Indian-Eskimo',159,2,2,0,0,0,0.893081761006,0.893081761006);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.8,'race','Asian-Pac-Islander',480,46,46,0,0,0,0.79375,0.79375);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.8,'race','Black',1561,48,48,0,0,0,0.909673286355,0.909673286355);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.8,'race','Other',135,7,7,0,0,0,0.851851851852,0.851851851852);
INSERT INTO "Subgroup Agreement" VALUES('Adult','Wide',1,1,0.8,'race','White',13946,1032,1032,0,0,0,0.810268177255,0.810268177255);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',1,0,0.05,'age group','30 to 49',4410,438,441,5,172,0,0.731065759637,0.731292517007);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',1,0,0.05,'age group','50 to 64',1323,171,170,3,63,0,0.650793650794,0.648526077098);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',1,0,0.05,'age group','65 or older',560,75,75,0,22,0,0.55,0.55);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',1,0,0.05,'age group','Under 30',1945,376,377,1,75,0,0.703856041131,0.704370179949);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',1,0,0.1,'age group','30 to 49',4410,60,60,0,25,0,0.730612244898,0.730612244898);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',1,0,0.1,'age group','50 to 64',1323,19,21,2,11,0,0.643235071807,0.644746787604);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',1,0,0.1,'age group','65 or older',560,10,11,1,6,0,0.508928571429,0.507142857143);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',1,0,0.1,'age group','Under 30',1945,54,56,2,16,0,0.702827763496,0.703856041131);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',1,0,0.15,'age group','30 to 49',4410,0,0,0,1,0,0.726984126984,0.726984126984);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',1,0,0.15,'age group','50 to 64',1323,1,2,1,2,0,0.640211640212,0.639455782313);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',1,0,0.15,'age group','65 or older',560,0,0,0,0,0,0.516071428571,0.516071428571);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',1,0,0.15,'age group','Under 30',1945,8,9,1,4,0,0.699742930591,0.700257069409);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',1,0,0.2,'age group','30 to 49',4410,0,0,0,0,0,0.726984126984,0.726984126984);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',1,0,0.2,'age group','50 to 64',1323,0,0,0,0,0,0.639455782313,0.639455782313);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',1,0,0.2,'age group','65 or older',560,0,0,0,0,0,0.516071428571,0.516071428571);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',1,0,0.2,'age group','Under 30',1945,1,1,0,0,0,0.698200514139,0.698200514139);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',1,0,0.5,'age group','30 to 49',4410,0,0,0,0,0,0.726984126984,0.726984126984);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',1,0,0.5,'age group','50 to 64',1323,0,0,0,0,0,0.639455782313,0.639455782313);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',1,0,0.5,'age group','65 or older',560,0,0,0,0,0,0.516071428571,0.516071428571);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',1,0,0.5,'age group','Under 30',1945,0,0,0,0,0,0.697686375321,0.697686375321);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',1,0,0.8,'age group','30 to 49',4410,0,0,0,0,0,0.726984126984,0.726984126984);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',1,0,0.8,'age group','50 to 64',1323,0,0,0,0,0,0.639455782313,0.639455782313);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',1,0,0.8,'age group','65 or older',560,0,0,0,0,0,0.516071428571,0.516071428571);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',1,0,0.8,'age group','Under 30',1945,0,0,0,0,0,0.697686375321,0.697686375321);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',2,0,0.05,'age group','30 to 49',4410,438,440,8,174,0,0.731065759637,0.730612244898);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',2,0,0.05,'age group','50 to 64',1323,171,171,2,62,0,0.650793650794,0.649281934996);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',2,0,0.05,'age group','65 or older',560,75,75,0,22,0,0.55,0.55);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',2,0,0.05,'age group','Under 30',1945,376,376,0,75,0,0.703856041131,0.703856041131);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',2,0,0.1,'age group','30 to 49',4410,60,60,0,26,0,0.730612244898,0.730612244898);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',2,0,0.1,'age group','50 to 64',1323,19,20,1,13,0,0.643235071807,0.643990929705);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',2,0,0.1,'age group','65 or older',560,10,11,1,6,0,0.508928571429,0.507142857143);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',2,0,0.1,'age group','Under 30',1945,54,55,1,15,0,0.702827763496,0.703341902314);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',2,0,0.15,'age group','30 to 49',4410,0,0,0,1,0,0.726984126984,0.726984126984);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',2,0,0.15,'age group','50 to 64',1323,1,2,1,2,0,0.640211640212,0.639455782313);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',2,0,0.15,'age group','65 or older',560,0,0,0,0,0,0.516071428571,0.516071428571);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',2,0,0.15,'age group','Under 30',1945,8,9,1,4,0,0.699742930591,0.700257069409);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',2,0,0.2,'age group','30 to 49',4410,0,0,0,0,0,0.726984126984,0.726984126984);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',2,0,0.2,'age group','50 to 64',1323,0,0,0,0,0,0.639455782313,0.639455782313);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',2,0,0.2,'age group','65 or older',560,0,0,0,0,0,0.516071428571,0.516071428571);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',2,0,0.2,'age group','Under 30',1945,1,1,0,0,0,0.698200514139,0.698200514139);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',2,0,0.5,'age group','30 to 49',4410,0,0,0,0,0,0.726984126984,0.726984126984);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',2,0,0.5,'age group','50 to 64',1323,0,0,0,0,0,0.639455782313,0.639455782313);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',2,0,0.5,'age group','65 or older',560,0,0,0,0,0,0.516071428571,0.516071428571);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',2,0,0.5,'age group','Under 30',1945,0,0,0,0,0,0.697686375321,0.697686375321);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',2,0,0.8,'age group','30 to 49',4410,0,0,0,0,0,0.726984126984,0.726984126984);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',2,0,0.8,'age group','50 to 64',1323,0,0,0,0,0,0.639455782313,0.639455782313);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',2,0,0.8,'age group','65 or older',560,0,0,0,0,0,0.516071428571,0.516071428571);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact-low',2,0,0.8,'age group','Under 30',1945,0,0,0,0,0,0.697686375321,0.697686375321);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',1,0,0.05,'age group','30 to 49',4410,438,438,0,0,0,0.731065759637,0.731065759637);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',1,0,0.05,'age group','50 to 64',1323,171,171,0,2,0,0.650793650794,0.650793650794);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',1,0,0.05,'age group','65 or older',560,75,75,0,0,0,0.55,0.55);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',1,0,0.05,'age group','Under 30',1945,376,376,0,0,0,0.703856041131,0.703856041131);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',1,0,0.1,'age group','30 to 49',4410,60,60,0,0,0,0.730612244898,0.730612244898);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',1,0,0.1,'age group','50 to 64',1323,19,19,0,0,0,0.643235071807,0.643235071807);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',1,0,0.1,'age group','65 or older',560,10,10,0,0,0,0.508928571429,0.508928571429);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',1,0,0.1,'age group','Under 30',1945,54,54,0,0,0,0.702827763496,0.702827763496);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',1,0,0.15,'age group','30 to 49',4410,0,0,0,0,0,0.726984126984,0.726984126984);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',1,0,0.15,'age group','50 to 64',1323,1,1,0,0,0,0.640211640212,0.640211640212);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',1,0,0.15,'age group','65 or older',560,0,0,0,0,0,0.516071428571,0.516071428571);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',1,0,0.15,'age group','Under 30',1945,8,8,0,0,0,0.699742930591,0.699742930591);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',1,0,0.2,'age group','30 to 49',4410,0,0,0,0,0,0.726984126984,0.726984126984);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',1,0,0.2,'age group','50 to 64',1323,0,0,0,0,0,0.639455782313,0.639455782313);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',1,0,0.2,'age group','65 or older',560,0,0,0,0,0,0.516071428571,0.516071428571);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',1,0,0.2,'age group','Under 30',1945,1,1,0,0,0,0.698200514139,0.698200514139);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',1,0,0.5,'age group','30 to 49',4410,0,0,0,0,0,0.726984126984,0.726984126984);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',1,0,0.5,'age group','50 to 64',1323,0,0,0,0,0,0.639455782313,0.639455782313);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',1,0,0.5,'age group','65 or older',560,0,0,0,0,0,0.516071428571,0.516071428571);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',1,0,0.5,'age group','Under 30',1945,0,0,0,0,0,0.697686375321,0.697686375321);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',1,0,0.8,'age group','30 to 49',4410,0,0,0,0,0,0.726984126984,0.726984126984);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',1,0,0.8,'age group','50 to 64',1323,0,0,0,0,0,0.639455782313,0.639455782313);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',1,0,0.8,'age group','65 or older',560,0,0,0,0,0,0.516071428571,0.516071428571);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',1,0,0.8,'age group','Under 30',1945,0,0,0,0,0,0.697686375321,0.697686375321);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',2,0,0.05,'age group','30 to 49',4410,438,438,0,0,0,0.731065759637,0.731065759637);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',2,0,0.05,'age group','50 to 64',1323,171,171,0,2,0,0.650793650794,0.650793650794);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',2,0,0.05,'age group','65 or older',560,75,75,0,0,0,0.55,0.55);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',2,0,0.05,'age group','Under 30',1945,376,376,0,0,0,0.703856041131,0.703856041131);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',2,0,0.1,'age group','30 to 49',4410,60,60,0,0,0,0.730612244898,0.730612244898);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',2,0,0.1,'age group','50 to 64',1323,19,19,0,0,0,0.643235071807,0.643235071807);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',2,0,0.1,'age group','65 or older',560,10,10,0,0,0,0.508928571429,0.508928571429);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',2,0,0.1,'age group','Under 30',1945,54,54,0,0,0,0.702827763496,0.702827763496);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',2,0,0.15,'age group','30 to 49',4410,0,0,0,0,0,0.726984126984,0.726984126984);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',2,0,0.15,'age group','50 to 64',1323,1,1,0,0,0,0.640211640212,0.640211640212);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',2,0,0.15,'age group','65 or older',560,0,0,0,0,0,0.516071428571,0.516071428571);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',2,0,0.15,'age group','Under 30',1945,8,8,0,0,0,0.699742930591,0.699742930591);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',2,0,0.2,'age group','30 to 49',4410,0,0,0,0,0,0.726984126984,0.726984126984);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',2,0,0.2,'age group','50 to 64',1323,0,0,0,0,0,0.639455782313,0.639455782313);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',2,0,0.2,'age group','65 or older',560,0,0,0,0,0,0.516071428571,0.516071428571);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',2,0,0.2,'age group','Under 30',1945,1,1,0,0,0,0.698200514139,0.698200514139);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',2,0,0.5,'age group','30 to 49',4410,0,0,0,0,0,0.726984126984,0.726984126984);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',2,0,0.5,'age group','50 to 64',1323,0,0,0,0,0,0.639455782313,0.639455782313);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',2,0,0.5,'age group','65 or older',560,0,0,0,0,0,0.516071428571,0.516071428571);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',2,0,0.5,'age group','Under 30',1945,0,0,0,0,0,0.697686375321,0.697686375321);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',2,0,0.8,'age group','30 to 49',4410,0,0,0,0,0,0.726984126984,0.726984126984);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',2,0,0.8,'age group','50 to 64',1323,0,0,0,0,0,0.639455782313,0.639455782313);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',2,0,0.8,'age group','65 or older',560,0,0,0,0,0,0.516071428571,0.516071428571);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Compact',2,0,0.8,'age group','Under 30',1945,0,0,0,0,0,0.697686375321,0.697686375321);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,0,0.05,'age group','30 to 49',4410,438,438,0,0,0,0.731065759637,0.731065759637);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,0,0.05,'age group','50 to 64',1323,171,171,0,0,0,0.650793650794,0.650793650794);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,0,0.05,'age group','65 or older',560,75,75,0,0,0,0.55,0.55);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,0,0.05,'age group','Under 30',1945,376,376,0,0,0,0.703856041131,0.703856041131);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,0,0.1,'age group','30 to 49',4410,60,60,0,0,0,0.730612244898,0.730612244898);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,0,0.1,'age group','50 to 64',1323,19,19,0,0,0,0.643235071807,0.643235071807);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,0,0.1,'age group','65 or older',560,10,10,0,0,0,0.508928571429,0.508928571429);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,0,0.1,'age group','Under 30',1945,54,54,0,0,0,0.702827763496,0.702827763496);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,0,0.15,'age group','30 to 49',4410,0,0,0,0,0,0.726984126984,0.726984126984);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,0,0.15,'age group','50 to 64',1323,1,1,0,0,0,0.640211640212,0.640211640212);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,0,0.15,'age group','65 or older',560,0,0,0,0,0,0.516071428571,0.516071428571);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,0,0.15,'age group','Under 30',1945,8,8,0,0,0,0.699742930591,0.699742930591);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,0,0.2,'age group','30 to 49',4410,0,0,0,0,0,0.726984126984,0.726984126984);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,0,0.2,'age group','50 to 64',1323,0,0,0,0,0,0.639455782313,0.639455782313);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,0,0.2,'age group','65 or older',560,0,0,0,0,0,0.516071428571,0.516071428571);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,0,0.2,'age group','Under 30',1945,1,1,0,0,0,0.698200514139,0.698200514139);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,0,0.5,'age group','30 to 49',4410,0,0,0,0,0,0.726984126984,0.726984126984);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,0,0.5,'age group','50 to 64',1323,0,0,0,0,0,0.639455782313,0.639455782313);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,0,0.5,'age group','65 or older',560,0,0,0,0,0,0.516071428571,0.516071428571);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,0,0.5,'age group','Under 30',1945,0,0,0,0,0,0.697686375321,0.697686375321);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,0,0.8,'age group','30 to 49',4410,0,0,0,0,0,0.726984126984,0.726984126984);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,0,0.8,'age group','50 to 64',1323,0,0,0,0,0,0.639455782313,0.639455782313);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,0,0.8,'age group','65 or older',560,0,0,0,0,0,0.516071428571,0.516071428571);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,0,0.8,'age group','Under 30',1945,0,0,0,0,0,0.697686375321,0.697686375321);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',2,0,0.05,'age group','30 to 49',4410,438,438,0,0,0,0.731065759637,0.731065759637);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',2,0,0.05,'age group','50 to 64',1323,171,171,0,0,0,0.650793650794,0.650793650794);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',2,0,0.05,'age group','65 or older',560,75,75,0,0,0,0.55,0.55);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',2,0,0.05,'age group','Under 30',1945,376,376,0,0,0,0.703856041131,0.703856041131);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',2,0,0.1,'age group','30 to 49',4410,60,60,0,0,0,0.730612244898,0.730612244898);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',2,0,0.1,'age group','50 to 64',1323,19,19,0,0,0,0.643235071807,0.643235071807);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',2,0,0.1,'age group','65 or older',560,10,10,0,0,0,0.508928571429,0.508928571429);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',2,0,0.1,'age group','Under 30',1945,54,54,0,0,0,0.702827763496,0.702827763496);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',2,0,0.15,'age group','30 to 49',4410,0,0,0,0,0,0.726984126984,0.726984126984);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',2,0,0.15,'age group','50 to 64',1323,1,1,0,0,0,0.640211640212,0.640211640212);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',2,0,0.15,'age group','65 or older',560,0,0,0,0,0,0.516071428571,0.516071428571);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',2,0,0.15,'age group','Under 30',1945,8,8,0,0,0,0.699742930591,0.699742930591);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',2,0,0.2,'age group','30 to 49',4410,0,0,0,0,0,0.726984126984,0.726984126984);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',2,0,0.2,'age group','50 to 64',1323,0,0,0,0,0,0.639455782313,0.639455782313);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',2,0,0.2,'age group','65 or older',560,0,0,0,0,0,0.516071428571,0.516071428571);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',2,0,0.2,'age group','Under 30',1945,1,1,0,0,0,0.698200514139,0.698200514139);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',2,0,0.5,'age group','30 to 49',4410,0,0,0,0,0,0.726984126984,0.726984126984);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',2,0,0.5,'age group','50 to 64',1323,0,0,0,0,0,0.639455782313,0.639455782313);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',2,0,0.5,'age group','65 or older',560,0,0,0,0,0,0.516071428571,0.516071428571);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',2,0,0.5,'age group','Under 30',1945,0,0,0,0,0,0.697686375321,0.697686375321);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',2,0,0.8,'age group','30 to 49',4410,0,0,0,0,0,0.726984126984,0.726984126984);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',2,0,0.8,'age group','50 to 64',1323,0,0,0,0,0,0.639455782313,0.639455782313);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',2,0,0.8,'age group','65 or older',560,0,0,0,0,0,0.516071428571,0.516071428571);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',2,0,0.8,'age group','Under 30',1945,0,0,0,0,0,0.697686375321,0.697686375321);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,1,0.05,'age group','30 to 49',4410,446,446,0,0,0,0.731065759637,0.731065759637);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,1,0.05,'age group','50 to 64',1323,176,176,0,0,0,0.650037792895,0.650037792895);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,1,0.05,'age group','65 or older',560,76,76,0,0,0,0.551785714286,0.551785714286);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,1,0.05,'age group','Under 30',1945,380,380,0,0,0,0.702827763496,0.702827763496);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,1,0.1,'age group','30 to 49',4410,61,61,0,0,0,0.730839002268,0.730839002268);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,1,0.1,'age group','50 to 64',1323,22,22,0,0,0,0.645502645503,0.645502645503);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,1,0.1,'age group','65 or older',560,11,11,0,0,0,0.507142857143,0.507142857143);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,1,0.1,'age group','Under 30',1945,56,56,0,0,0,0.703856041131,0.703856041131);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,1,0.15,'age group','30 to 49',4410,0,0,0,0,0,0.726984126984,0.726984126984);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,1,0.15,'age group','50 to 64',1323,2,2,0,0,0,0.639455782313,0.639455782313);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,1,0.15,'age group','65 or older',560,0,0,0,0,0,0.516071428571,0.516071428571);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,1,0.15,'age group','Under 30',1945,9,9,0,0,0,0.700257069409,0.700257069409);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,1,0.2,'age group','30 to 49',4410,0,0,0,0,0,0.726984126984,0.726984126984);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,1,0.2,'age group','50 to 64',1323,0,0,0,0,0,0.639455782313,0.639455782313);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,1,0.2,'age group','65 or older',560,0,0,0,0,0,0.516071428571,0.516071428571);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,1,0.2,'age group','Under 30',1945,1,1,0,0,0,0.698200514139,0.698200514139);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,1,0.5,'age group','30 to 49',4410,0,0,0,0,0,0.726984126984,0.726984126984);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,1,0.5,'age group','50 to 64',1323,0,0,0,0,0,0.639455782313,0.639455782313);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,1,0.5,'age group','65 or older',560,0,0,0,0,0,0.516071428571,0.516071428571);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,1,0.5,'age group','Under 30',1945,0,0,0,0,0,0.697686375321,0.697686375321);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,1,0.8,'age group','30 to 49',4410,0,0,0,0,0,0.726984126984,0.726984126984);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,1,0.8,'age group','50 to 64',1323,0,0,0,0,0,0.639455782313,0.639455782313);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,1,0.8,'age group','65 or older',560,0,0,0,0,0,0.516071428571,0.516071428571);
INSERT INTO "Subgroup Agreement" VALUES('Bank','Wide',1,1,0.8,'age group','Under 30',1945,0,0,0,0,0,0.697686375321,0.697686375321);
CREATE TABLE "Top K" (
"dataset" TEXT,
  "configuration" TEXT,
  "trial" INTEGER,
  "quantized" INTEGER,
  "capacity" REAL,
  "n" INTEGER,
  "selected" INTEGER,
  "changed" INTEGER,
  "overlap" INTEGER,
  "base_observed_positive" INTEGER,
  "encrypted_observed_positive" INTEGER,
  "encrypted_boundary_gap" REAL,
  "twice_guard" REAL,
  "gap_exceeds_twice_guard" INTEGER
);
INSERT INTO "Top K" VALUES('Adult','Compact-low',1,0,0.05,16281,815,2,813,764,764,0.00168205489602,0.979631707676,0);
INSERT INTO "Top K" VALUES('Adult','Compact-low',1,0,0.1,16281,1629,2,1627,1396,1394,0.00170788926688,0.979631707676,0);
INSERT INTO "Top K" VALUES('Adult','Compact-low',1,0,0.2,16281,3257,7,3250,2350,2352,0.00272983919852,0.979631707676,0);
INSERT INTO "Top K" VALUES('Adult','Compact-low',2,0,0.05,16281,815,3,812,764,765,0.00137607725712,0.979631707676,0);
INSERT INTO "Top K" VALUES('Adult','Compact-low',2,0,0.1,16281,1629,2,1627,1396,1396,0.000791376481534,0.979631707676,0);
INSERT INTO "Top K" VALUES('Adult','Compact-low',2,0,0.2,16281,3257,6,3251,2350,2352,0.00113292831443,0.979631707676,0);
INSERT INTO "Top K" VALUES('Adult','Compact',1,0,0.05,16281,815,0,815,764,764,0.000730992670741,0.00282552644954,0);
INSERT INTO "Top K" VALUES('Adult','Compact',1,0,0.1,16281,1629,0,1629,1396,1396,0.00109468161427,0.00282552644954,0);
INSERT INTO "Top K" VALUES('Adult','Compact',1,0,0.2,16281,3257,0,3257,2350,2350,3.28486420479e-05,0.00282552644954,0);
INSERT INTO "Top K" VALUES('Adult','Compact',2,0,0.05,16281,815,0,815,764,764,0.000716649084501,0.00282552644954,0);
INSERT INTO "Top K" VALUES('Adult','Compact',2,0,0.1,16281,1629,0,1629,1396,1396,0.00108788209943,0.00282552644954,0);
INSERT INTO "Top K" VALUES('Adult','Compact',2,0,0.2,16281,3257,0,3257,2350,2350,3.05501943798e-05,0.00282552644954,0);
INSERT INTO "Top K" VALUES('Adult','Wide',1,0,0.05,16281,815,0,815,764,764,0.000724840959032,8.28166259997e-06,1);
INSERT INTO "Top K" VALUES('Adult','Wide',1,0,0.1,16281,1629,0,1629,1396,1396,0.001095415692,8.28166259997e-06,1);
INSERT INTO "Top K" VALUES('Adult','Wide',1,0,0.2,16281,3257,0,3257,2350,2350,3.76684450672e-05,8.28166259997e-06,1);
INSERT INTO "Top K" VALUES('Adult','Wide',2,0,0.05,16281,815,0,815,764,764,0.000724795571317,8.28166259997e-06,1);
INSERT INTO "Top K" VALUES('Adult','Wide',2,0,0.1,16281,1629,0,1629,1396,1396,0.00109540036087,8.28166259997e-06,1);
INSERT INTO "Top K" VALUES('Adult','Wide',2,0,0.2,16281,3257,0,3257,2350,2350,3.76598918881e-05,8.28166259997e-06,1);
INSERT INTO "Top K" VALUES('Adult','Wide',1,1,0.05,16281,815,0,815,764,764,0.00108339880605,8.34340700512e-06,1);
INSERT INTO "Top K" VALUES('Adult','Wide',1,1,0.1,16281,1629,0,1629,1396,1396,0.000381492436903,8.34340700512e-06,1);
INSERT INTO "Top K" VALUES('Adult','Wide',1,1,0.2,16281,3257,0,3257,2350,2350,0.00062558861018,8.34340700512e-06,1);
INSERT INTO "Top K" VALUES('Bank','Compact-low',1,0,0.05,8238,412,1,411,249,248,0.00137950809148,0.126481052031,0);
INSERT INTO "Top K" VALUES('Bank','Compact-low',1,0,0.1,8238,824,4,820,447,450,4.15731118006e-05,0.126481052031,0);
INSERT INTO "Top K" VALUES('Bank','Compact-low',1,0,0.2,8238,1648,7,1641,804,804,7.12183674985e-05,0.126481052031,0);
INSERT INTO "Top K" VALUES('Bank','Compact-low',2,0,0.05,8238,412,1,411,249,248,0.000761446051223,0.126481052031,0);
INSERT INTO "Top K" VALUES('Bank','Compact-low',2,0,0.1,8238,824,4,820,447,448,6.62275203305e-05,0.126481052031,0);
INSERT INTO "Top K" VALUES('Bank','Compact-low',2,0,0.2,8238,1648,5,1643,804,802,0.000165468416141,0.126481052031,0);
INSERT INTO "Top K" VALUES('Bank','Compact',1,0,0.05,8238,412,1,411,249,248,5.48876678019e-06,0.000299629184188,0);
INSERT INTO "Top K" VALUES('Bank','Compact',1,0,0.1,8238,824,0,824,447,447,6.48447871754e-05,0.000299629184188,0);
INSERT INTO "Top K" VALUES('Bank','Compact',1,0,0.2,8238,1648,0,1648,804,804,0.000720288116496,0.000299629184188,1);
INSERT INTO "Top K" VALUES('Bank','Compact',2,0,0.05,8238,412,0,412,249,249,1.45696876168e-05,0.000299629184188,0);
INSERT INTO "Top K" VALUES('Bank','Compact',2,0,0.1,8238,824,0,824,447,447,6.00576408472e-05,0.000299629184188,0);
INSERT INTO "Top K" VALUES('Bank','Compact',2,0,0.2,8238,1648,0,1648,804,804,0.000717020207231,0.000299629184188,1);
INSERT INTO "Top K" VALUES('Bank','Wide',1,0,0.05,8238,412,0,412,249,249,1.7805896757e-08,8.92987104096e-07,0);
INSERT INTO "Top K" VALUES('Bank','Wide',1,0,0.1,8238,824,0,824,447,447,6.37442297613e-05,8.92987104096e-07,1);
INSERT INTO "Top K" VALUES('Bank','Wide',1,0,0.2,8238,1648,0,1648,804,804,0.000714965449651,8.92987104096e-07,1);
INSERT INTO "Top K" VALUES('Bank','Wide',2,0,0.05,8238,412,1,411,249,248,4.61186822065e-09,8.92987104096e-07,0);
INSERT INTO "Top K" VALUES('Bank','Wide',2,0,0.1,8238,824,0,824,447,447,6.37070680791e-05,8.92987104096e-07,1);
INSERT INTO "Top K" VALUES('Bank','Wide',2,0,0.2,8238,1648,0,1648,804,804,0.0007149824311,8.92987104096e-07,1);
INSERT INTO "Top K" VALUES('Bank','Wide',1,1,0.05,8238,412,1,411,248,247,5.53036816342e-09,8.87083510926e-07,0);
INSERT INTO "Top K" VALUES('Bank','Wide',1,1,0.1,8238,824,0,824,455,455,3.25601723361e-09,8.87083510926e-07,0);
INSERT INTO "Top K" VALUES('Bank','Wide',1,1,0.2,8238,1648,0,1648,807,807,0.000167849644782,8.87083510926e-07,1);
CREATE INDEX decisions_index ON "Decision Agreement"(dataset,configuration,trial,threshold);
CREATE INDEX batches_index ON "Batch Results"(dataset,configuration,phase,trial);
CREATE VIEW "Test decision fidelity" AS SELECT dataset,configuration,trial,threshold,quantized,n,flips,1.0*flips/n AS flip_rate,1.0*deferred/n AS defer_rate,accepted_flips,error_exceeds_guard FROM "Decision Agreement";
CREATE VIEW "Test batch efficiency" AS SELECT dataset,configuration,quantized,SUM(rows) AS records,SUM(total_ms)/SUM(rows) AS ms_per_record,1.0*(SUM(input_bytes)+SUM(output_bytes))/SUM(rows) AS bytes_per_record FROM "Batch Results" WHERE phase='Test' GROUP BY dataset,configuration,quantized;
COMMIT;
