# Where this sample data came from

Downloaded from NCBI Nucleotide with the E-utilities `efetch` interface
(`db=nuccore`, `rettype=fasta_cds_na`) on 2026-12-13.

## ecoli_sample.fasta

100 coding sequences drawn at random (`random.seed(2026)`) from the 3417 CDS
of the *Escherichia coli* str. K-12 substr. MG1655 chromosome NC_000913.3 that passed
the filters below: https://www.ncbi.nlm.nih.gov/nuccore/NC_000913.3

## human_sample.fasta

51 human RefSeq coding sequences, one per gene (curated NM_ records preferred
over predicted XM_ models, longest CDS kept per gene), retrieved with one query per gene
symbol against Homo sapiens RefSeq mRNA: https://www.ncbi.nlm.nih.gov/nuccore

## Filters applied to both sets

Length divisible by 3, at least 300 nt, only A/C/G/T, starts with ATG, ends with a
stop codon, no internal stop codon.

## Header format

`>gene|locus_tag|protein_id|NC_000913.3` for E. coli and `>gene|RefSeq_accession` for
human. The original NCBI definition lines are listed below so every record can be
traced back.

### ecoli_sample.fasta

- 966 nt - `lcl|NC_000913.3_cds_NP_415161.1_620 [gene=lipA] [locus_tag=b0628] [db_xref=UniProtKB/Swiss-Prot:P60716] [protein=lipoyl synthase] [protein_id=NP_415161.1] [location=complement(659251..660216)] [gbkey=CDS]`
- 861 nt - `lcl|NC_000913.3_cds_NP_416239.1_1718 [gene=yniA] [locus_tag=b1725] [db_xref=UniProtKB/Swiss-Prot:P77739] [protein=putative kinase YniA] [protein_id=NP_416239.1] [location=1807796..1808656] [gbkey=CDS]`
- 567 nt - `lcl|NC_000913.3_cds_NP_417175.1_2656 [gene=yqaB] [locus_tag=b2690] [db_xref=UniProtKB/Swiss-Prot:P77475] [protein=fructose-1-phosphate phosphatase YqaB] [protein_id=NP_417175.1] [location=complement(2816937..2817503)] [gbkey=CDS]`
- 777 nt - `lcl|NC_000913.3_cds_NP_417219.1_2700 [gene=ygbM] [locus_tag=b2739] [db_xref=UniProtKB/Swiss-Prot:Q46891] [protein=putative 2-oxo-tetronate isomerase YgbM] [protein_id=NP_417219.1] [location=2864236..2865012] [gbkey=CDS]`
- 696 nt - `lcl|NC_000913.3_cds_NP_417896.1_3375 [gene=yhhW] [locus_tag=b3439] [db_xref=UniProtKB/Swiss-Prot:P46852] [protein=quercetin 2,3-dioxygenase] [protein_id=NP_417896.1] [location=complement(3578950..3579645)] [gbkey=CDS]`
- 1164 nt - `lcl|NC_000913.3_cds_NP_415069.1_526 [gene=intD] [locus_tag=b0537] [db_xref=UniProtKB/Swiss-Prot:P24218] [protein=putative integrase] [protein_id=NP_415069.1] [location=complement(564815..565978)] [gbkey=CDS]`
- 1269 nt - `lcl|NC_000913.3_cds_NP_415702.1_1160 [gene=umuC] [locus_tag=b1184] [db_xref=UniProtKB/Swiss-Prot:P04152] [protein=DNA polymerase V catalytic protein] [protein_id=NP_415702.1] [location=1231186..1232454] [gbkey=CDS]`
- 567 nt - `lcl|NC_000913.3_cds_NP_417665.1_3144 [gene=kdsC] [locus_tag=b3198] [db_xref=UniProtKB/Swiss-Prot:P0ABZ4] [protein=3-deoxy-D-manno-octulosonate 8-phosphate phosphatase KdsC] [protein_id=NP_417665.1] [location=3342273..3342839] [gbkey=CDS]`
- 411 nt - `lcl|NC_000913.3_cds_NP_417772.1_3249 [gene=rplP] [locus_tag=b3313] [db_xref=UniProtKB/Swiss-Prot:P0ADY7] [protein=50S ribosomal subunit protein L16] [protein_id=NP_417772.1] [location=complement(3448759..3449169)] [gbkey=CDS]`
- 4563 nt - `lcl|NC_000913.3_cds_YP_026189.1_2926 [gene=yghJ] [locus_tag=b4466] [db_xref=UniProtKB/Swiss-Prot:P0CK95] [protein=putative mayloidogenic protein] [protein_id=YP_026189.1] [location=complement(3114550..3119112)] [gbkey=CDS]`
- 858 nt - `lcl|NC_000913.3_cds_NP_416765.1_2244 [gene=menB] [locus_tag=b2262] [db_xref=UniProtKB/Swiss-Prot:P0ABU0] [protein=1,4-dihydroxy-2-naphthoyl-CoA synthase] [protein_id=NP_416765.1] [location=complement(2375962..2376819)] [gbkey=CDS]`
- 720 nt - `lcl|NC_000913.3_cds_NP_418548.1_4045 [gene=dcuR] [locus_tag=b4124] [db_xref=UniProtKB/Swiss-Prot:P0AD01] [protein=DNA-binding transcriptional activator DcuR] [protein_id=NP_418548.1] [location=complement(4349315..4350034)] [gbkey=CDS]`
- 369 nt - `lcl|NC_000913.3_cds_NP_417530.2_3009 [gene=folB] [locus_tag=b3058] [db_xref=UniProtKB/Swiss-Prot:P0AC16] [protein=dihydroneopterin aldolase] [protein_id=NP_417530.2] [location=complement(3204221..3204589)] [gbkey=CDS]`
- 1080 nt - `lcl|NC_000913.3_cds_NP_417400.1_2877 [gene=fbaA] [locus_tag=b2925] [db_xref=UniProtKB/Swiss-Prot:P0AB71] [protein=fructose-bisphosphate aldolase class II] [protein_id=NP_417400.1] [location=complement(3070165..3071244)] [gbkey=CDS]`
- 1431 nt - `lcl|NC_000913.3_cds_NP_418298.4_3792 [gene=yihF] [locus_tag=b3861] [db_xref=UniProtKB/Swiss-Prot:P32128] [protein=DUF945 domain-containing protein YihF] [protein_id=NP_418298.4] [location=4044199..4045629] [gbkey=CDS]`
- 435 nt - `lcl|NC_000913.3_cds_NP_418517.1_4014 [gene=phnO] [locus_tag=b4093] [db_xref=UniProtKB/Swiss-Prot:P16691] [protein=aminoalkylphosphonate N-acetyltransferase] [protein_id=NP_418517.1] [location=complement(4315104..4315538)] [gbkey=CDS]`
- 417 nt - `lcl|NC_000913.3_cds_NP_418480.1_3975 [gene=yjbQ] [locus_tag=b4056] [db_xref=UniProtKB/Swiss-Prot:P0AF48] [protein=PF01894 family protein YjbQ] [protein_id=NP_418480.1] [location=4270238..4270654] [gbkey=CDS]`
- 342 nt - `lcl|NC_000913.3_cds_NP_417107.2_2597 [gene=bamE] [locus_tag=b2617] [db_xref=UniProtKB/Swiss-Prot:P0A937] [protein=outer membrane protein assembly factor BamE] [protein_id=NP_417107.2] [location=2753605..2753946] [gbkey=CDS]`
- 1374 nt - `lcl|NC_000913.3_cds_NP_418395.1_3890 [gene=argH] [locus_tag=b3960] [db_xref=UniProtKB/Swiss-Prot:P11447] [protein=argininosuccinate lyase] [protein_id=NP_418395.1] [location=4156850..4158223] [gbkey=CDS]`
- 690 nt - `lcl|NC_000913.3_cds_NP_418502.1_3998 [gene=yjcO] [locus_tag=b4078] [db_xref=UniProtKB/Swiss-Prot:P0AF56] [protein=Sel1 repeat-containing protein YjcO] [protein_id=NP_418502.1] [location=complement(4296436..4297125)] [gbkey=CDS]`
- 885 nt - `lcl|NC_000913.3_cds_NP_417594.3_3072 [gene=garR] [locus_tag=b3125] [db_xref=UniProtKB/Swiss-Prot:P0ABQ2] [protein=tartronate semialdehyde reductase] [protein_id=NP_417594.3] [location=complement(3271867..3272751)] [gbkey=CDS]`
- 1329 nt - `lcl|NC_000913.3_cds_NP_416867.1_2346 [gene=dsdA] [locus_tag=b2366] [db_xref=UniProtKB/Swiss-Prot:P00926] [protein=D-serine ammonia-lyase] [protein_id=NP_416867.1] [location=2479202..2480530] [gbkey=CDS]`
- 765 nt - `lcl|NC_000913.3_cds_NP_415794.1_1260 [gene=pgpB] [locus_tag=b1278] [db_xref=UniProtKB/Swiss-Prot:P0A924] [protein=phosphatidylglycerophosphatase B] [protein_id=NP_415794.1] [location=1339330..1340094] [gbkey=CDS]`
- 405 nt - `lcl|NC_000913.3_cds_NP_414554.1_13 [gene=yaaI] [locus_tag=b0013] [db_xref=UniProtKB/Swiss-Prot:P28696] [protein=DUF2541 domain-containing protein YaaI] [protein_id=NP_414554.1] [location=complement(11382..11786)] [gbkey=CDS]`
- 1158 nt - `lcl|NC_000913.3_cds_NP_417731.1_3209 [gene=acrE] [locus_tag=b3265] [db_xref=UniProtKB/Swiss-Prot:P24180] [protein=multidrug efflux pump membrane fusion lipoprotein AcrE] [protein_id=NP_417731.1] [location=3413864..3415021] [gbkey=CDS]`
- 1476 nt - `lcl|NC_000913.3_cds_NP_414967.1_426 [gene=ampG] [locus_tag=b0433] [db_xref=UniProtKB/Swiss-Prot:P0AE16] [protein=muropeptide:H(+) symporter] [protein_id=NP_414967.1] [location=complement(452070..453545)] [gbkey=CDS]`
- 3882 nt - `lcl|NC_000913.3_cds_NP_415118.1_579 [gene=entF] [locus_tag=b0586] [db_xref=UniProtKB/Swiss-Prot:P11454] [protein=apo-serine activating enzyme] [protein_id=NP_415118.1] [location=614157..618038] [gbkey=CDS]`
- 1461 nt - `lcl|NC_000913.3_cds_NP_416060.1_1529 [gene=ydfI] [locus_tag=b1542] [db_xref=UniProtKB/Swiss-Prot:P77260] [protein=putative oxidoreductase YdfI] [protein_id=NP_416060.1] [location=complement(1629453..1630913)] [gbkey=CDS]`
- 981 nt - `lcl|NC_000913.3_cds_NP_418729.1_4222 [gene=nanS] [locus_tag=b4309] [db_xref=UniProtKB/Swiss-Prot:P39370] [protein=N-acetyl-9-O-acetylneuraminate esterase] [protein_id=NP_418729.1] [location=complement(4536614..4537594)] [gbkey=CDS]`
- 1146 nt - `lcl|NC_000913.3_cds_NP_415047.1_504 [gene=glxK] [locus_tag=b0514] [db_xref=UniProtKB/Swiss-Prot:P77364] [protein=glycerate 2-kinase 2] [protein_id=NP_415047.1] [location=541888..543033] [gbkey=CDS]`
- 762 nt - `lcl|NC_000913.3_cds_NP_416908.1_2390 [gene=cysZ] [locus_tag=b2413] [db_xref=UniProtKB/Swiss-Prot:P0A6J3] [protein=sulfate:H(+) symporter] [protein_id=NP_416908.1] [location=2531463..2532224] [gbkey=CDS]`
- 696 nt - `lcl|NC_000913.3_cds_NP_414603.1_61 [gene=araD] [locus_tag=b0061] [db_xref=UniProtKB/Swiss-Prot:P08203] [protein=L-ribulose-5-phosphate 4-epimerase AraD] [protein_id=NP_414603.1] [location=complement(65855..66550)] [gbkey=CDS]`
- 783 nt - `lcl|NC_000913.3_cds_NP_418720.1_4211 [gene=sgcR] [locus_tag=b4300] [db_xref=UniProtKB/Swiss-Prot:P39361] [protein=putative DNA-binding transcriptional regulator SgcR] [protein_id=NP_418720.1] [location=complement(4526106..4526888)] [gbkey=CDS]`
- 1197 nt - `lcl|NC_000913.3_cds_NP_418074.1_3560 [gene=kbl] [locus_tag=b3617] [db_xref=UniProtKB/Swiss-Prot:P0AB77] [protein=2-amino-3-ketobutyrate CoA ligase] [protein_id=NP_418074.1] [location=complement(3791355..3792551)] [gbkey=CDS]`
- 879 nt - `lcl|NC_000913.3_cds_NP_417105.1_2595 [gene=nadK] [locus_tag=b2615] [db_xref=UniProtKB/Swiss-Prot:P0A7B3] [protein=NAD kinase] [protein_id=NP_417105.1] [location=2750831..2751709] [gbkey=CDS]`
- 1845 nt - `lcl|NC_000913.3_cds_NP_418047.1_3532 [gene=selB] [locus_tag=b3590] [db_xref=UniProtKB/Swiss-Prot:P14081] [protein=selenocysteyl-tRNA-specific translation elongation factor] [protein_id=NP_418047.1] [location=complement(3758017..3759861)] [gbkey=CDS]`
- 912 nt - `lcl|NC_000913.3_cds_NP_416211.1_1690 [gene=ydiP] [locus_tag=b1696] [db_xref=UniProtKB/Swiss-Prot:P77402] [protein=DNA-binding transcriptional regulator YdiP] [protein_id=NP_416211.1] [location=complement(1778390..1779301)] [gbkey=CDS]`
- 642 nt - `lcl|NC_000913.3_cds_NP_415623.1_1079 [gene=lpoB] [locus_tag=b1105] [db_xref=UniProtKB/Swiss-Prot:P0AB38] [protein=outer membrane lipoprotein - activator of MrcB activity] [protein_id=NP_415623.1] [location=1162638..1163279] [gbkey=CDS]`
- 1011 nt - `lcl|NC_000913.3_cds_NP_416653.1_2130 [gene=mglC] [locus_tag=b2148] [db_xref=UniProtKB/Swiss-Prot:P23200] [protein=D-galactose/methyl-galactoside ABC transporter membrane subunit] [protein_id=NP_416653.1] [location=complement(2236743..2237753)] [gbkey=CDS]`
- 516 nt - `lcl|NC_000913.3_cds_NP_415851.1_1322 [gene=ogt] [locus_tag=b1335] [db_xref=UniProtKB/Swiss-Prot:P0AFH0] [protein=methylated-DNA--[protein]-cysteine S-methyltransferase] [protein_id=NP_415851.1] [location=complement(1399721..1400236)] [gbkey=CDS]`
- 567 nt - `lcl|NC_000913.3_cds_NP_416389.4_1873 [gene=yecM] [locus_tag=b1875] [db_xref=UniProtKB/Swiss-Prot:P52007] [protein=putative metal-binding enzyme YecM] [protein_id=NP_416389.4] [location=complement(1959280..1959846)] [gbkey=CDS]`
- 414 nt - `lcl|NC_000913.3_cds_NP_416438.1_1926 [gene=yedD] [locus_tag=b1928] [db_xref=UniProtKB/Swiss-Prot:P31063] [protein=lipoprotein YedD] [protein_id=NP_416438.1] [location=complement(2007677..2008090)] [gbkey=CDS]`
- 387 nt - `lcl|NC_000913.3_cds_NP_418664.2_4161 [gene=ridA] [locus_tag=b4243] [db_xref=UniProtKB/Swiss-Prot:P0AF93] [protein=enamine/imine deaminase, redox-regulated chaperone] [protein_id=NP_418664.2] [location=complement(4470527..4470913)] [gbkey=CDS]`
- 1479 nt - `lcl|NC_000913.3_cds_NP_416550.1_2031 [gene=wzxC] [locus_tag=b2046] [db_xref=UniProtKB/Swiss-Prot:P77377] [protein=colanic acid repeat unit flippase] [protein_id=NP_416550.1] [location=complement(2118680..2120158)] [gbkey=CDS]`
- 318 nt - `lcl|NC_000913.3_cds_NP_418373.1_3869 [gene=metJ] [locus_tag=b3938] [db_xref=UniProtKB/Swiss-Prot:P0A8U6] [protein=DNA-binding transcriptional repressor MetJ] [protein_id=NP_418373.1] [location=complement(4128078..4128395)] [gbkey=CDS]`
- 480 nt - `lcl|NC_000913.3_cds_NP_417226.1_2707 [gene=ispF] [locus_tag=b2746] [db_xref=UniProtKB/Swiss-Prot:P62617] [protein=2-C-methyl-D-erythritol 2,4-cyclodiphosphate synthase] [protein_id=NP_417226.1] [location=complement(2871301..2871780)] [gbkey=CDS]`
- 405 nt - `lcl|NC_000913.3_cds_NP_417851.4_3329 [gene=hofP] [locus_tag=b3392] [db_xref=UniProtKB/Swiss-Prot:P45750] [protein=DNA utilization protein HofP] [protein_id=NP_417851.4] [location=complement(3520615..3521019)] [gbkey=CDS]`
- 540 nt - `lcl|NC_000913.3_cds_NP_414946.4_405 [gene=yajI] [locus_tag=b0412] [db_xref=UniProtKB/Swiss-Prot:P46122] [protein=putative lipoprotein YajI] [protein_id=NP_414946.4] [location=complement(432312..432851)] [gbkey=CDS]`
- 765 nt - `lcl|NC_000913.3_cds_YP_026261.1_3752 [gene=yigE] [locus_tag=b4482] [db_xref=UniProtKB/Swiss-Prot:P27840] [protein=DUF2233 domain-containing protein YigE] [protein_id=YP_026261.1] [location=complement(4000292..4001056)] [gbkey=CDS]`
- 342 nt - `lcl|NC_000913.3_cds_NP_416353.1_1836 [gene=yebY] [locus_tag=b1839] [db_xref=UniProtKB/Swiss-Prot:P64506] [protein=DUF2511 domain-containing protein YebY] [protein_id=NP_416353.1] [location=complement(1923365..1923706)] [gbkey=CDS]`
- 960 nt - `lcl|NC_000913.3_cds_NP_415009.1_469 [gene=aes] [locus_tag=b0476] [db_xref=UniProtKB/Swiss-Prot:P23872] [protein=acetylesterase] [protein_id=NP_415009.1] [location=complement(499014..499973)] [gbkey=CDS]`
- 1224 nt - `lcl|NC_000913.3_cds_YP_026190.1_2930 [gene=glcF] [locus_tag=b4467] [db_xref=UniProtKB/Swiss-Prot:P52074] [protein=glycolate dehydrogenase, [Fe-S] subunit] [protein_id=YP_026190.1] [location=complement(3124236..3125459)] [gbkey=CDS]`
- 1626 nt - `lcl|NC_000913.3_cds_NP_417351.1_2826 [gene=yqeB] [locus_tag=b2875] [db_xref=UniProtKB/Swiss-Prot:Q46808] [protein=XdhC-CoxI family protein YqeB] [protein_id=NP_417351.1] [location=complement(3012614..3014239)] [gbkey=CDS]`
- 618 nt - `lcl|NC_000913.3_cds_NP_416106.1_1580 [gene=ynfG] [locus_tag=b1589] [db_xref=UniProtKB/Swiss-Prot:P0AAJ1] [protein=putative oxidoreductase YnfG] [protein_id=NP_416106.1] [location=1662990..1663607] [gbkey=CDS]`
- 591 nt - `lcl|NC_000913.3_cds_NP_416063.1_1533 [gene=pinQ] [locus_tag=b1545] [db_xref=UniProtKB/Swiss-Prot:P77170] [protein=putative recombinase PinQ] [protein_id=NP_416063.1] [location=1633622..1634212] [gbkey=CDS]`
- 393 nt - `lcl|NC_000913.3_cds_NP_416944.1_2426 [gene=yffR] [locus_tag=b2449] [db_xref=UniProtKB/Swiss-Prot:P76549] [protein=uncharacterized protein YffR] [protein_id=NP_416944.1] [location=2563980..2564372] [gbkey=CDS]`
- 1017 nt - `lcl|NC_000913.3_cds_NP_415280.3_734 [gene=galE] [locus_tag=b0759] [db_xref=UniProtKB/Swiss-Prot:P09147] [protein=UDP-glucose 4-epimerase] [protein_id=NP_415280.3] [location=complement(791039..792055)] [gbkey=CDS]`
- 1506 nt - `lcl|NC_000913.3_cds_NP_417884.1_3361 [gene=glpD] [locus_tag=b3426] [db_xref=UniProtKB/Swiss-Prot:P13035] [protein=aerobic glycerol 3-phosphate dehydrogenase] [protein_id=NP_417884.1] [location=3562013..3563518] [gbkey=CDS]`
- 1416 nt - `lcl|NC_000913.3_cds_NP_418164.4_3658 [gene=tnaA] [locus_tag=b3708] [db_xref=UniProtKB/Swiss-Prot:P0A853] [protein=tryptophanase] [protein_id=NP_418164.4] [location=3888730..3890145] [gbkey=CDS]`
- 1485 nt - `lcl|NC_000913.3_cds_YP_026252.1_3719 [gene=gpp] [locus_tag=b3779] [db_xref=UniProtKB/Swiss-Prot:P25552] [protein=guanosine-5'-triphosphate,3'-diphosphate phosphatase] [protein_id=YP_026252.1] [location=complement(3962745..3964229)] [gbkey=CDS]`
- 2019 nt - `lcl|NC_000913.3_cds_NP_417552.1_3031 [gene=fadH] [locus_tag=b3081] [db_xref=UniProtKB/Swiss-Prot:P42593] [protein=2,4-dienoyl-CoA reductase] [protein_id=NP_417552.1] [location=3231665..3233683] [gbkey=CDS]`
- 669 nt - `lcl|NC_000913.3_cds_NP_416186.4_1664 [gene=ydhX] [locus_tag=b1671] [db_xref=UniProtKB/Swiss-Prot:P77375] [protein=putative 4Fe-4S ferredoxin-like protein YdhX] [protein_id=NP_416186.4] [location=complement(1750345..1751013)] [gbkey=CDS]`
- 663 nt - `lcl|NC_000913.3_cds_NP_414668.1_126 [gene=can] [locus_tag=b0126] [db_xref=UniProtKB/Swiss-Prot:P61517] [protein=carbonic anhydrase 2] [protein_id=NP_414668.1] [location=complement(142008..142670)] [gbkey=CDS]`
- 816 nt - `lcl|NC_000913.3_cds_NP_418194.1_3688 [gene=atpB] [locus_tag=b3738] [db_xref=UniProtKB/Swiss-Prot:P0AB98] [protein=ATP synthase Fo complex subunit a] [protein_id=NP_418194.1] [location=complement(3921236..3922051)] [gbkey=CDS]`
- 1428 nt - `lcl|NC_000913.3_cds_NP_416515.1_1994 [gene=sbcB] [locus_tag=b2011] [db_xref=UniProtKB/Swiss-Prot:P04995] [protein=exodeoxyribonuclease I] [protein_id=NP_416515.1] [location=2082756..2084183] [gbkey=CDS]`
- 1005 nt - `lcl|NC_000913.3_cds_NP_416480.1_1961 [gene=msrP] [locus_tag=b1971] [db_xref=UniProtKB/Swiss-Prot:P76342] [protein=protein-L-methionine sulfoxide reductase catalytic subunit MsrP] [protein_id=NP_416480.1] [location=2039478..2040482] [gbkey=CDS]`
- 1980 nt - `lcl|NC_000913.3_cds_NP_416963.1_2445 [gene=aegA] [locus_tag=b2468] [db_xref=UniProtKB/Swiss-Prot:P37127] [protein=putative oxidoreductase AegA] [protein_id=NP_416963.1] [location=complement(2583546..2585525)] [gbkey=CDS]`
- 1728 nt - `lcl|NC_000913.3_cds_NP_416773.1_2252 [gene=yfbK] [locus_tag=b2270] [db_xref=UniProtKB/Swiss-Prot:P76481] [protein=IPR002035/DUF3520 domain-containing protein YfbK] [protein_id=NP_416773.1] [location=complement(2383995..2385722)] [gbkey=CDS]`
- 1653 nt - `lcl|NC_000913.3_cds_NP_415013.1_473 [gene=ushA] [locus_tag=b0480] [db_xref=UniProtKB/Swiss-Prot:P07024] [protein=5'-nucleotidase/UDP-sugar hydrolase] [protein_id=NP_415013.1] [location=504914..506566] [gbkey=CDS]`
- 837 nt - `lcl|NC_000913.3_cds_NP_416659.1_2136 [gene=yeiG] [locus_tag=b2154] [db_xref=UniProtKB/Swiss-Prot:P33018] [protein=S-formylglutathione hydrolase/S-lactoylglutathione hydrolase] [protein_id=NP_416659.1] [location=2243910..2244746] [gbkey=CDS]`
- 540 nt - `lcl|NC_000913.3_cds_NP_417590.2_3069 [gene=yhaB] [locus_tag=b3120] [db_xref=UniProtKB/Swiss-Prot:P11865] [protein=protein YhaB] [protein_id=NP_417590.2] [location=3267854..3268393] [gbkey=CDS]`
- 720 nt - `lcl|NC_000913.3_cds_NP_417435.1_2912 [gene=trmB] [locus_tag=b2960] [db_xref=UniProtKB/Swiss-Prot:P0A8I5] [protein=tRNA m(7)G46 methyltransferase] [protein_id=NP_417435.1] [location=complement(3102133..3102852)] [gbkey=CDS]`
- 300 nt - `lcl|NC_000913.3_cds_NP_417153.1_2635 [gene=ygaV] [locus_tag=b2667] [db_xref=UniProtKB/Swiss-Prot:P77295] [protein=putative DNA-binding transcriptional regulator YgaV] [protein_id=NP_417153.1] [location=2797211..2797510] [gbkey=CDS]`
- 807 nt - `lcl|NC_000913.3_cds_NP_415144.1_605 [gene=rna] [locus_tag=b0611] [db_xref=UniProtKB/Swiss-Prot:P21338] [protein=RNase I] [protein_id=NP_415144.1] [location=complement(644197..645003)] [gbkey=CDS]`
- 2727 nt - `lcl|NC_000913.3_cds_NP_416786.4_2265 [gene=nuoG] [locus_tag=b2283] [db_xref=UniProtKB/Swiss-Prot:P33602] [protein=NADH:quinone oxidoreductase subunit G] [protein_id=NP_416786.4] [location=complement(2397439..2400165)] [gbkey=CDS]`
- 2253 nt - `lcl|NC_000913.3_cds_NP_417192.1_2673 [gene=hypF] [locus_tag=b2712] [db_xref=UniProtKB/Swiss-Prot:P30131] [protein=carbamoyl--[HypE] ligase] [protein_id=NP_417192.1] [location=complement(2835173..2837425)] [gbkey=CDS]`
- 999 nt - `lcl|NC_000913.3_cds_NP_418653.1_4150 [gene=fbp] [locus_tag=b4232] [db_xref=UniProtKB/Swiss-Prot:P0A993] [protein=fructose-1,6-bisphosphatase 1] [protein_id=NP_418653.1] [location=complement(4454611..4455609)] [gbkey=CDS]`
- 2652 nt - `lcl|NC_000913.3_cds_NP_418391.1_3886 [gene=ppc] [locus_tag=b3956] [db_xref=UniProtKB/Swiss-Prot:P00864] [protein=phosphoenolpyruvate carboxylase] [protein_id=NP_418391.1] [location=complement(4150447..4153098)] [gbkey=CDS]`
- 810 nt - `lcl|NC_000913.3_cds_NP_417662.1_3141 [gene=mlaF] [locus_tag=b3195] [db_xref=UniProtKB/Swiss-Prot:P63386] [protein=intermembrane phospholipid transport system, ATP binding subunit MlaF] [protein_id=NP_417662.1] [location=complement(3339256..3340065)] [gbkey=CDS]`
- 477 nt - `lcl|NC_000913.3_cds_NP_417109.1_2599 [gene=ratA] [locus_tag=b2619] [db_xref=UniProtKB/Swiss-Prot:P0AGL5] [protein=ribosome association toxin RatA] [protein_id=NP_417109.1] [location=complement(2754288..2754764)] [gbkey=CDS]`
- 1041 nt - `lcl|NC_000913.3_cds_NP_416656.1_2133 [gene=galS] [locus_tag=b2151] [db_xref=UniProtKB/Swiss-Prot:P25748] [protein=DNA-binding transcriptional dual regulator GalS] [protein_id=NP_416656.1] [location=complement(2240628..2241668)] [gbkey=CDS]`
- 1368 nt - `lcl|NC_000913.3_cds_NP_417277.1_2758 [gene=sdaB] [locus_tag=b2797] [db_xref=UniProtKB/Swiss-Prot:P30744] [protein=L-serine deaminase II] [protein_id=NP_417277.1] [location=2929576..2930943] [gbkey=CDS]`
- 2640 nt - `lcl|NC_000913.3_cds_NP_415899.1_1370 [gene=ydbH] [locus_tag=b1381] [db_xref=UniProtKB/Swiss-Prot:P52645] [protein=putative intermembrane phospholipid transport protein YdbH] [protein_id=NP_415899.1] [location=1443051..1445690] [gbkey=CDS]`
- 1356 nt - `lcl|NC_000913.3_cds_NP_416763.1_2242 [gene=menE] [locus_tag=b2260] [db_xref=UniProtKB/Swiss-Prot:P37353] [protein=o-succinylbenzoate--CoA ligase] [protein_id=NP_416763.1] [location=complement(2373648..2375003)] [gbkey=CDS]`
- 2220 nt - `lcl|NC_000913.3_cds_YP_026196.1_2965 [gene=ygiQ] [locus_tag=b4469] [db_xref=UniProtKB/Swiss-Prot:Q46861] [protein=radical SAM superfamily protein YgiQ] [protein_id=YP_026196.1] [location=complement(3158927..3161146)] [gbkey=CDS]`
- 339 nt - `lcl|NC_000913.3_cds_NP_417048.1_2534 [gene=glnB] [locus_tag=b2553] [db_xref=UniProtKB/Swiss-Prot:P0A9Z1] [protein=nitrogen regulatory protein PII-1] [protein_id=NP_417048.1] [location=complement(2687070..2687408)] [gbkey=CDS]`
- 762 nt - `lcl|NC_000913.3_cds_NP_417224.1_2705 [gene=umpG] [locus_tag=b2744] [db_xref=UniProtKB/Swiss-Prot:P0A840] [protein=broad specificity 5'(3')-nucleotidase and polyphosphatase] [protein_id=NP_417224.1] [location=complement(2869513..2870274)] [gbkey=CDS]`
- 366 nt - `lcl|NC_000913.3_cds_NP_417245.1_2726 [gene=queD] [locus_tag=b2765] [db_xref=UniProtKB/Swiss-Prot:P65870] [protein=6-carboxy-5,6,7,8-tetrahydropterin synthase] [protein_id=NP_417245.1] [location=2892214..2892579] [gbkey=CDS]`
- 771 nt - `lcl|NC_000913.3_cds_NP_414670.1_128 [gene=yadH] [locus_tag=b0128] [db_xref=UniProtKB/Swiss-Prot:P0AFN6] [protein=putative ABC transporter membrane subunit YadH] [protein_id=NP_414670.1] [location=143702..144472] [gbkey=CDS]`
- 1521 nt - `lcl|NC_000913.3_cds_NP_417543.1_3022 [gene=aer] [locus_tag=b3072] [db_xref=UniProtKB/Swiss-Prot:P50466] [protein=aerotaxis receptor] [protein_id=NP_417543.1] [location=complement(3217556..3219076)] [gbkey=CDS]`
- 1299 nt - `lcl|NC_000913.3_cds_NP_415707.1_1165 [gene=dadA] [locus_tag=b1189] [db_xref=UniProtKB/Swiss-Prot:P0A6J5] [protein=D-amino acid dehydrogenase] [protein_id=NP_415707.1] [location=1237571..1238869] [gbkey=CDS]`
- 369 nt - `lcl|NC_000913.3_cds_NP_418466.1_3960 [gene=dgkA] [locus_tag=b4042] [db_xref=UniProtKB/Swiss-Prot:P0ABN1] [protein=diacylglycerol kinase] [protein_id=NP_418466.1] [location=4256637..4257005] [gbkey=CDS]`
- 1641 nt - `lcl|NC_000913.3_cds_NP_415214.1_670 [gene=pgm] [locus_tag=b0688] [db_xref=UniProtKB/Swiss-Prot:P36938] [protein=phosphoglucomutase] [protein_id=NP_415214.1] [location=713558..715198] [gbkey=CDS]`
- 2637 nt - `lcl|NC_000913.3_cds_NP_418737.1_4230 [gene=fimD] [locus_tag=b4317] [db_xref=UniProtKB/Swiss-Prot:P30130] [protein=type I fimbriae usher protein] [protein_id=NP_418737.1] [location=4545096..4547732] [gbkey=CDS]`
- 981 nt - `lcl|NC_000913.3_cds_NP_414793.2_253 [gene=insH1] [locus_tag=b0259] [db_xref=UniProtKB/Swiss-Prot:P0CE49] [protein=IS5 transposase and trans-activator] [protein_id=NP_414793.2] [location=complement(274101..275081)] [gbkey=CDS]`
- 960 nt - `lcl|NC_000913.3_cds_NP_418167.1_3661 [gene=yidZ] [locus_tag=b3711] [db_xref=UniProtKB/Swiss-Prot:P31463] [protein=DNA-binding transcriptional dual regulator YidZ] [protein_id=NP_418167.1] [location=3892765..3893724] [gbkey=CDS]`
- 450 nt - `lcl|NC_000913.3_cds_NP_417270.1_2751 [gene=yqcA] [locus_tag=b2790] [db_xref=UniProtKB/Swiss-Prot:P65367] [protein=putative flavodoxin YqcA] [protein_id=NP_417270.1] [location=complement(2922535..2922984)] [gbkey=CDS]`
- 441 nt - `lcl|NC_000913.3_cds_NP_418006.1_3488 [gene=yiaC] [locus_tag=b3550] [db_xref=UniProtKB/Swiss-Prot:P37664] [protein=peptidyl-lysine N-acetyltransferase YiaC] [protein_id=NP_418006.1] [location=3713652..3714092] [gbkey=CDS]`
- 1047 nt - `lcl|NC_000913.3_cds_NP_418232.2_3725 [gene=wzzE] [locus_tag=b3785] [db_xref=UniProtKB/Swiss-Prot:P0AG00] [protein=enterobacterial common antigen polysaccharide co-polymerase] [protein_id=NP_418232.2] [location=3969031..3970077] [gbkey=CDS]`
- 822 nt - `lcl|NC_000913.3_cds_NP_417776.1_3253 [gene=rplB] [locus_tag=b3317] [db_xref=UniProtKB/Swiss-Prot:P60422] [protein=50S ribosomal subunit protein L2] [protein_id=NP_417776.1] [location=complement(3450543..3451364)] [gbkey=CDS]`

### human_sample.fasta

- 444 nt - `HBB|NM_000518.5`
- 429 nt - `HBA1|NM_000558.5`
- 1182 nt - `TP53|NM_001407264.1`
- 3498 nt - `EGFR|NM_001346899.2`
- 1128 nt - `ACTB|NM_001101.5`
- 1008 nt - `GAPDH|NM_001289745.3`
- 3447 nt - `FBF1|NM_001319193.2`
- 333 nt - `INS|NM_001185098.2`
- 2154 nt - `BRCA1|NM_001408450.1`
- 4443 nt - `CFTR|NM_000492.4`
- 4395 nt - `COL1A1|NM_000088.4`
- 570 nt - `KRAS|NM_001369786.1`
- 1212 nt - `PTEN|NM_000314.8`
- 1554 nt - `ALDH2|NM_000690.4`
- 465 nt - `SOD1|NM_000454.5`
- 447 nt - `LYZ|NM_000239.3`
- 1032 nt - `APOE|NM_001302688.2`
- 702 nt - `TNF|NM_000594.4`
- 639 nt - `IL6|NM_000600.5`
- 1377 nt - `CD4|NM_001382707.1`
- 1098 nt - `HLA-A|NM_002116.8`
- 612 nt - `RPL13A|NM_012423.4`
- 1395 nt - `TUBB|NM_001293212.2`
- 9771 nt - `MKI67|NM_002417.5`
- 699 nt - `VEGFA|NM_001171623.2`
- 300 nt - `CXCL8|NM_000584.4`
- 2169 nt - `STAT3|XM_054316991.1`
- 996 nt - `JUN|NM_002228.4`
- 1143 nt - `FOS|NM_005252.4`
- 2577 nt - `EEF2|NM_001961.4`
- 954 nt - `RPLP0|NM_053275.4`
- 1128 nt - `ACTG1|NM_001199954.3`
- 2565 nt - `HSP90AA1|NM_001017963.3`
- 453 nt - `CALM1|NM_001363670.2`
- 1638 nt - `G6PD|NM_000402.4`
- 1005 nt - `LDHB|NM_001174097.3`
- 1776 nt - `PKM|XM_054378185.1`
- 1305 nt - `ENO1|NM_001353346.3`
- 1884 nt - `CRAT|XM_054361982.1`
- 474 nt - `GPX1|NM_001329455.2`
- 825 nt - `NQO1|NM_000903.3`
- 867 nt - `HMOX1|NM_002133.3`
- 1257 nt - `SERPINA1|NM_001127702.2`
- 2601 nt - `FGA|NM_000508.5`
- 13692 nt - `APOB|NM_000384.3`
- 1428 nt - `LPL|NM_000237.3`
- 735 nt - `ADIPOQ|NM_001177800.2`
- 504 nt - `LEP|NM_000230.3`
- 654 nt - `GH1|NM_000515.5`
- 687 nt - `PRL|XM_054355931.1`
- 1338 nt - `TUBB4B|NM_006088.6`
