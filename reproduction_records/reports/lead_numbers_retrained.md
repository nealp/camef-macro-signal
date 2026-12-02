# Lead's reported numbers: retrained arms and diagnostics (2026-11-24 05:58)

These are the numbers Research Lead 2 reports. They are for the independent verifier to check. Units are squared errors of z-scored index levels, as upstream reports them. "batch mean" is upstream's aggregation: the mean over batches of 10 (in file order, last batch short) of the batch's mean error. "example mean" is the plain mean over all elements.

## 1. Every run with a saved export

| run name | n | MSE batch mean | MSE example mean | repeat-last-bar MSE batch mean | best epoch | lowest validation MSE | training-log test MSE at that epoch |
|---|---|---|---|---|---|---|---|
| e140_full_sorted | 305 | 0.0008409772584284418 | 0.0008528814416619715 | 0.0004980337321681711 |  |  |  |
| e140_full_zip | 305 | 0.0008678698269153418 | 0.0008793375794829861 | 0.0005942549402151904 |  |  |  |
| e140_full_zip_shuf_s0 | 305 | 0.0009006041900373531 | 0.0009062762334561234 | 0.0005990849223178436 |  |  |  |
| e140_full_zip_shuf_s1 | 305 | 0.0012432267426088495 | 0.0012006335193208767 | 0.0008264184630589448 |  |  |  |
| e140_full_zip_shuf_s2 | 305 | 0.0012340502005453893 | 0.0011993250709204574 | 0.0007565810899787031 |  |  |  |
| e140_full_zip_tf433 | 305 | 0.0008678698269153418 | 0.0008793375794829861 | 0.0005942549402151904 |  |  |  |
| e35_full_sorted | 305 | 0.00037219352510064015 | 0.00037715592092781323 | 0.0002171789896804947 |  |  |  |
| e35_full_zip | 305 | 0.0004729724390061358 | 0.00047900873240403424 | 0.0003169213106842553 |  |  |  |
| e35_full_zip_shuf_s0 | 305 | 0.0004462821008587994 | 0.00044040849393002816 | 0.0003173667528743661 |  |  |  |
| e35_full_zip_shuf_s1 | 305 | 0.0004848579953982998 | 0.00045535351894802613 | 0.0003450342191147844 |  |  |  |
| e35_full_zip_shuf_s2 | 305 | 0.0004780769037895017 | 0.00048007488689687304 | 0.0003411406962829873 |  |  |  |
| e35_full_zip_tf433 | 305 | 0.0004729724390061358 | 0.00047900873240403424 | 0.0003169213106842553 |  |  |  |
| e70_full_sorted | 305 | 0.0004895803062577353 | 0.000495515697717623 | 0.00027105098575222697 |  |  |  |
| e70_full_zip | 305 | 0.000632598224595974 | 0.00064244720435498 | 0.00035483721502607484 |  |  |  |
| e70_full_zip_shuf_s0 | 305 | 0.0006253553572687331 | 0.0006181288149517683 | 0.0003747755241295181 |  |  |  |
| e70_full_zip_shuf_s1 | 305 | 0.0007216880924922107 | 0.0006759844807435592 | 0.00045403149233277457 |  |  |  |
| e70_full_zip_shuf_s2 | 305 | 0.0005728220056989775 | 0.0005761996049678713 | 0.0004001549010123136 |  |  |  |
| e70_full_zip_tf433 | 305 | 0.000632598224595974 | 0.00064244720435498 | 0.00035483721502607484 |  |  |  |
| m140_train_zip | 915 | 0.0009882750446428806 | 0.000992135865090172 | 0.0006692424683116175 |  |  |  |
| m140_vali_zip | 306 | 0.0008893805059173539 | 0.0008608730500293034 | 0.000612941481579448 |  |  |  |
| m35_train_zip | 916 | 0.000425077503143194 | 0.00042623192216410284 | 0.00032041929557572504 |  |  |  |
| m35_vali_zip | 306 | 0.00041093703741933467 | 0.0004010134187835061 | 0.00029085753555981454 |  |  |  |
| m70_train_zip | 916 | 0.0005760034522149403 | 0.0005774970293163642 | 0.00039007643240638305 |  |  |  |
| m70_vali_zip | 306 | 0.0004835874890520926 | 0.0004738985052183792 | 0.0003437966661516151 |  |  |  |
| p140_all_zip_s0 | 305 | 0.0009085999305305116 | 0.000922027861235574 | 0.0005942549402151904 |  |  |  |
| p140_all_zip_s1 | 305 | 0.0009140355177567058 | 0.0009275626832427084 | 0.0005942549402151904 |  |  |  |
| p140_all_zip_s2 | 305 | 0.0009145130760273004 | 0.0009277271189697872 | 0.0005942549402151904 |  |  |  |
| p140_type_zip_s0 | 305 | 0.0009186418318143086 | 0.0009313496619830992 | 0.0005942549402151904 |  |  |  |
| p140_type_zip_s1 | 305 | 0.0009411385282723599 | 0.0009542162633107926 | 0.0005942549402151904 |  |  |  |
| p140_type_zip_s2 | 305 | 0.0009377080185478181 | 0.0009504520025983291 | 0.0005942549402151904 |  |  |  |
| p35_all_zip_s0 | 305 | 0.0004918568950796596 | 0.0004984613883496241 | 0.0003169213106842553 |  |  |  |
| p35_all_zip_s1 | 305 | 0.00047463367758055494 | 0.0004813122299016064 | 0.0003169213106842553 |  |  |  |
| p35_all_zip_s2 | 305 | 0.0004796437655947147 | 0.000486145599595544 | 0.0003169213106842553 |  |  |  |
| p35_type_zip_s0 | 305 | 0.0004413648063884712 | 0.0004474642097465686 | 0.0003169213106842553 |  |  |  |
| p35_type_zip_s1 | 305 | 0.0004915324352641228 | 0.0004987504327853047 | 0.0003169213106842553 |  |  |  |
| p35_type_zip_s2 | 305 | 0.0004657420368329295 | 0.0004710233522543769 | 0.0003169213106842553 |  |  |  |
| p70_all_zip_s0 | 305 | 0.0006625782953289715 | 0.0006704632202534159 | 0.00035483721502607484 |  |  |  |
| p70_all_zip_s1 | 305 | 0.0006255923752510622 | 0.0006336562501200993 | 0.00035483721502607484 |  |  |  |
| p70_all_zip_s2 | 305 | 0.0006714311972172783 | 0.0006806387394676788 | 0.00035483721502607484 |  |  |  |
| p70_type_zip_s0 | 305 | 0.0006712837070985123 | 0.0006817171243332304 | 0.00035483721502607484 |  |  |  |
| p70_type_zip_s1 | 305 | 0.0006387126887480509 | 0.0006486248025571777 | 0.00035483721502607484 |  |  |  |
| p70_type_zip_s2 | 305 | 0.0006572197518618069 | 0.0006653742358264512 | 0.00035483721502607484 |  |  |  |
| t140_full_zip_s0_hf | 305 | 0.008864496067593583 | 0.008916820445291474 | 0.0005942549402151904 | 9 | 0.007231860058405134 | 0.008864496067593583 |
| t140_full_zip_s0_stage1 | 305 | 0.007084781191547406 | 0.0071264943042393895 | 0.0005942549402151904 | 10 | 0.005730951633506078 | 0.007084781191547405 |
| t140_full_zip_s0_stage1_shuf | 305 | 0.0010120195824006796 | 0.001016892444537942 | 0.0005990849223178436 | 10 | 0.0012088072777790063 | 0.0010120195824006794 |
| t140_full_zip_s1_stage1 | 305 | 0.011015051888993195 | 0.01113806240580265 | 0.0005942549402151904 | 10 | 0.008893949093396218 | 0.011015051888993195 |
| t140_full_zip_s1_stage1_shuf | 305 | 0.0012247647650631432 | 0.0011891758820915187 | 0.0008264184630589448 | 9 | 0.0010501049214046872 | 0.0012247647650631432 |
| t140_full_zip_s2_stage1 | 305 | 0.006980565780734107 | 0.007069620022266432 | 0.0005942549402151904 | 9 | 0.00669318044274873 | 0.006980565780734107 |
| t140_full_zip_s2_stage1_shuf | 305 | 0.0027780150119131094 | 0.0027028444042157805 | 0.0007565810899787031 | 6 | 0.002270050339731295 | 0.0027780150119131094 |
| t140_notext_zip_s0_hf | 305 | 0.00576415620392673 | 0.005847376399500971 | 0.0005942549402151904 | 10 | 0.0048905711200319 | 0.00576415620392673 |
| t140_notext_zip_s0_stage1 | 305 | 0.00649350554125471 | 0.006572233652157709 | 0.0005942549402151904 | 10 | 0.005627857701629755 | 0.00649350554125471 |
| t140_notext_zip_s0_stage1_shuf | 305 | 0.0012544072309749318 | 0.0012629679806501022 | 0.0005990849223178436 | 10 | 0.0013448535634553458 | 0.0012544072309749314 |
| t140_notext_zip_s1_stage1 | 305 | 0.00635485534516751 | 0.006446785345905392 | 0.0005942549402151904 | 9 | 0.005743590055226104 | 0.00635485534516751 |
| t140_notext_zip_s1_stage1_shuf | 305 | 0.001283620954475889 | 0.0012518037839658136 | 0.0008264184630589448 | 9 | 0.0010678278935224651 | 0.0012836209544758895 |
| t140_notext_zip_s2_stage1 | 305 | 0.015401417766612554 | 0.01549926680146808 | 0.0005942549402151904 | 9 | 0.012346897510564987 | 0.015401417766612554 |
| t140_notext_zip_s2_stage1_shuf | 305 | 0.002233247090520648 | 0.0021839767989134382 | 0.0007565810899787031 | 4 | 0.0019401120151143513 | 0.002233247090520648 |
| t35_full_sorted_s0_stage1 | 305 | 0.04324772439281156 | 0.04392481296161533 | 0.0002171789896804947 | 10 | 0.04979646015175701 | 0.043247724392811576 |
| t35_full_sorted_s1_stage1 | 305 | 0.01749337223500404 | 0.017745580779768868 | 0.0002171789896804947 | 8 | 0.019782843120084916 | 0.017493372235004044 |
| t35_full_sorted_s2_stage1 | 305 | 0.006375569660806654 | 0.006409847011284821 | 0.0002171789896804947 | 8 | 0.007289462316014248 | 0.006375569660806655 |
| t35_full_zip_s0_hf | 305 | 0.025833581260390544 | 0.02609350518585945 | 0.0003169213106842553 | 9 | 0.024320393260507146 | 0.02583358126039055 |
| t35_full_zip_s0_stage1 | 305 | 0.01207578178990554 | 0.012250483329051546 | 0.0003169213106842553 | 10 | 0.010538781080827998 | 0.01207578178990554 |
| t35_full_zip_s0_stage1_shuf | 305 | 0.0008613684352178871 | 0.0008589928275997236 | 0.0003173667528743661 | 8 | 0.0008784371324640727 | 0.0008613684352178871 |
| t35_full_zip_s1_stage1_r2 | 305 | 0.012888383814616053 | 0.012905504842032503 | 0.0003169213106842553 | 9 | 0.010726311004541245 | 0.012888383814616053 |
| t35_full_zip_s1_stage1_shuf | 305 | 0.00045416729237768636 | 0.00043095559815190443 | 0.0003450342191147844 | 10 | 0.0005125341289223259 | 0.0004541672923776863 |
| t35_full_zip_s2_stage1 | 305 | 0.009961799965912692 | 0.010002167054652487 | 0.0003169213106842553 | 10 | 0.007329881749193399 | 0.009961799965912692 |
| t35_full_zip_s2_stage1_shuf | 305 | 0.0004990530984391761 | 0.0004992262472262831 | 0.0003411406962829873 | 7 | 0.0006646352340848621 | 0.0004990530984391761 |
| t35_notext_sorted_s0_stage1 | 305 | 0.015498630000926491 | 0.015732151939829048 | 0.0002171789896804947 | 10 | 0.01579329582290594 | 0.01549863000092649 |
| t35_notext_sorted_s1_stage1 | 305 | 0.01287357521046121 | 0.013066894998055488 | 0.0002171789896804947 | 9 | 0.013338441644782094 | 0.012873575210461213 |
| t35_notext_sorted_s2_stage1 | 305 | 0.0038189864008544567 | 0.003870325036848332 | 0.0002171789896804947 | 10 | 0.005531641674485368 | 0.0038189864008544567 |
| t35_notext_zip_s0_hf | 305 | 0.008661044083960399 | 0.008751568916675502 | 0.0003169213106842553 | 8 | 0.007862595318257056 | 0.008661044083960399 |
| t35_notext_zip_s0_stage1 | 305 | 0.006309911965746425 | 0.006343183265175355 | 0.0003169213106842553 | 10 | 0.004871791190633008 | 0.006309911965746424 |
| t35_notext_zip_s0_stage1_shuf | 305 | 0.0005525538305130714 | 0.0005289664746924025 | 0.0003173667528743661 | 7 | 0.0006713803368208719 | 0.0005525538305130714 |
| t35_notext_zip_s1_stage1 | 305 | 0.010665022723248476 | 0.010724087203134088 | 0.0003169213106842553 | 10 | 0.00845834684844582 | 0.010665022723248473 |
| t35_notext_zip_s1_stage1_shuf | 305 | 0.0009850544375108413 | 0.0009227456652280747 | 0.0003450342191147844 | 9 | 0.0007952127290496704 | 0.0009850544375108413 |
| t35_notext_zip_s2_stage1 | 305 | 0.010998678187913492 | 0.011141284601255337 | 0.0003169213106842553 | 9 | 0.009596341089804748 | 0.010998678187913488 |
| t35_notext_zip_s2_stage1_shuf | 305 | 0.0008910226345742499 | 0.000879555381299346 | 0.0003411406962829873 | 10 | 0.0008561953289964017 | 0.0008910226345742498 |
| t35_notextcl_zip_s0_stage1 | 305 | 0.009783669973404662 | 0.009914222403745622 | 0.0003169213106842553 | 8 | 0.009105884023276091 | 0.00978366997340466 |
| t35_notextcl_zip_s1_stage1 | 305 | 0.005319600915127669 | 0.005386249932105063 | 0.0003169213106842553 | 9 | 0.0046654486999426256 | 0.005319600915127669 |
| t35_notextcl_zip_s2_stage1 | 305 | 0.014097413307546313 | 0.014217363246366204 | 0.0003169213106842553 | 8 | 0.01349175217886204 | 0.014097413307546313 |
| t70_full_zip_s0_hf | 305 | 0.03487527120215693 | 0.035050297604201794 | 0.00035483721502607484 | 9 | 0.026080117154276692 | 0.03487527120215693 |
| t70_full_zip_s0_stage1 | 305 | 0.022133892036267283 | 0.02237740266459558 | 0.00035483721502607484 | 10 | 0.02125340306315111 | 0.022133892036267283 |
| t70_full_zip_s0_stage1_shuf | 305 | 0.001860750197046748 | 0.001842479735055652 | 0.0003747755241295181 | 7 | 0.0017315687332734528 | 0.0018607501970467483 |
| t70_full_zip_s1_stage1 | 305 | 0.02236996376299908 | 0.022611141398962052 | 0.00035483721502607484 | 9 | 0.019603566460806115 | 0.02236996376299908 |
| t70_full_zip_s1_stage1_shuf | 305 | 0.0007664499679528476 | 0.000708942149613943 | 0.00045403149233277457 | 10 | 0.0007034770398046947 | 0.0007664499679528478 |
| t70_full_zip_s2_stage1 | 305 | 0.005210574718244956 | 0.005280882832006822 | 0.00035483721502607484 | 10 | 0.004672468339879914 | 0.0052105747182449565 |
| t70_full_zip_s2_stage1_shuf | 305 | 0.001255763032025061 | 0.0012625159242313627 | 0.0004001549010123136 | 4 | 0.0011894078505048646 | 0.001255763032025061 |
| t70_notext_zip_s0_hf | 305 | 0.006082954512005225 | 0.006143055587279322 | 0.00035483721502607484 | 10 | 0.0050854978402971604 | 0.006082954512005226 |
| t70_notext_zip_s0_stage1 | 305 | 0.013906224958784985 | 0.014097504265039874 | 0.00035483721502607484 | 10 | 0.011829374844008308 | 0.013906224958784985 |
| t70_notext_zip_s0_stage1_shuf | 305 | 0.0005684328549697125 | 0.0005647464012200918 | 0.0003747755241295181 | 7 | 0.0007282337886843992 | 0.0005684328549697125 |
| t70_notext_zip_s1_stage1 | 305 | 0.014360642079291044 | 0.014335053488467846 | 0.00035483721502607484 | 10 | 0.012187498952710998 | 0.014360642079291044 |
| t70_notext_zip_s1_stage1_shuf | 305 | 0.0007610354212734617 | 0.0007167750639696652 | 0.00045403149233277457 | 10 | 0.000788134542561799 | 0.0007610354212734617 |
| t70_notext_zip_s2_stage1 | 305 | 0.012709699310919474 | 0.012740302711305817 | 0.00035483721502607484 | 9 | 0.010262382662479906 | 0.012709699310919474 |
| t70_notext_zip_s2_stage1_shuf | 305 | 0.0008634675060539597 | 0.0008589622926281228 | 0.0004001549010123136 | 9 | 0.0008343111332773549 | 0.0008634675060539597 |
| x140_all_zip_shuf_s0 | 305 | 0.0009947903608713627 | 0.0009984617832794486 | 0.0005990849223178436 |  |  |  |
| x140_all_zip_shuf_s1 | 305 | 0.0012705369716665075 | 0.0012285279634891677 | 0.0008264184630589448 |  |  |  |
| x140_all_zip_shuf_s2 | 305 | 0.002799704277546551 | 0.002739986537709104 | 0.0007565810899787031 |  |  |  |
| x140_type_zip_shuf_s0 | 305 | 0.000979120301568407 | 0.000979922489147387 | 0.0005990849223178436 |  |  |  |
| x140_type_zip_shuf_s1 | 305 | 0.0012348126559462201 | 0.001195953157573972 | 0.0008264184630589448 |  |  |  |
| x140_type_zip_shuf_s2 | 305 | 0.0027856944622796373 | 0.002707029708942346 | 0.0007565810899787031 |  |  |  |
| x35_all_zip_shuf_s0 | 305 | 0.0007787302730284602 | 0.0007767996636347708 | 0.0003173667528743661 |  |  |  |
| x35_all_zip_shuf_s1 | 305 | 0.0004483093305399884 | 0.00042649062223972363 | 0.0003450342191147844 |  |  |  |
| x35_all_zip_shuf_s2 | 305 | 0.000524942975505993 | 0.0005237938000866451 | 0.0003411406962829873 |  |  |  |
| x35_type_zip_shuf_s0 | 305 | 0.0008964624756343039 | 0.0008985465775372605 | 0.0003173667528743661 |  |  |  |
| x35_type_zip_shuf_s1 | 305 | 0.00048035326652070144 | 0.00045851117951313514 | 0.0003450342191147844 |  |  |  |
| x35_type_zip_shuf_s2 | 305 | 0.0004742508009693034 | 0.00047598872049733475 | 0.0003411406962829873 |  |  |  |
| x70_all_zip_shuf_s0 | 305 | 0.001961958229006436 | 0.0019246464799692728 | 0.0003747755241295181 |  |  |  |
| x70_all_zip_shuf_s1 | 305 | 0.0007508636033235564 | 0.0006979907140693461 | 0.00045403149233277457 |  |  |  |
| x70_all_zip_shuf_s2 | 305 | 0.0013156381696286664 | 0.0013128695159181573 | 0.0004001549010123136 |  |  |  |
| x70_type_zip_shuf_s0 | 305 | 0.0018145491536702748 | 0.0018015848453828225 | 0.0003747755241295181 |  |  |  |
| x70_type_zip_shuf_s1 | 305 | 0.0007358860627104378 | 0.0006833445452482505 | 0.00045403149233277457 |  |  |  |
| x70_type_zip_shuf_s2 | 305 | 0.001253460196374874 | 0.0012623988088132406 | 0.0004001549010123136 |  |  |  |

## 2. Pairs of arms (lead's `pair_table.py`)

Paired z is the mean of the per-example difference in squared error (full minus text removed) over its standard error, by example and with examples grouped by announcement date.

### 35 bars, zip order, MOMENT init stage1, 10 epochs
paper: text removed 0.00074, full 0.0004886
| seed | full retrained | text removed | text removed, contrastive kept | full vs text removed | paired z by example / by date | examples where full is better | best epoch full / removed | best validation MSE full / removed | repeat-last-bar, same examples | released checkpoint, same examples |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.01207578 | 0.00630991 | 0.00978367 | +91.4% | +9.06 / +8.80 | 31.1% | 10 / 10 | 0.010539 / 0.004872 | 0.00031692 | 0.00047297 |
| 1 | 0.01288838 | 0.01066502 | 0.00531960 | +20.8% | +1.90 / +1.82 | 45.2% | 9 / 10 | 0.010726 / 0.008458 | 0.00031692 | 0.00047297 |
| 2 | 0.00996180 | 0.01099868 | 0.01409741 | -9.4% | -1.13 / -1.08 | 52.1% | 10 / 9 | 0.007330 / 0.009596 | 0.00031692 | 0.00047297 |
| mean | 0.01164199 | 0.00932454 | 0.00973356 | +24.9% over seeds [0, 1, 2] | | | | 0.009532 / 0.007642 | | |
largest difference between an export and its training log at the best epoch: 0.00e+00

### 35 bars, zip order, MOMENT init stage1, shuffled split, 10 epochs
paper: text removed 0.00074, full 0.0004886
| seed | full retrained | text removed | text removed, contrastive kept | full vs text removed | paired z by example / by date | examples where full is better | best epoch full / removed | best validation MSE full / removed | repeat-last-bar, same examples | released checkpoint, same examples |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.00086137 | 0.00055255 | not run | +55.9% | +3.94 / +3.75 | 36.1% | 8 / 7 | 0.000878 / 0.000671 | 0.00031737 | 0.00044628 |
| 1 | 0.00045417 | 0.00098505 | not run | -53.9% | -3.20 / -3.19 | 57.0% | 10 / 9 | 0.000513 / 0.000795 | 0.00034503 | 0.00048486 |
| 2 | 0.00049905 | 0.00089102 | not run | -44.0% | -4.43 / -4.35 | 56.1% | 7 / 10 | 0.000665 / 0.000856 | 0.00034114 | 0.00047808 |
| mean | 0.00060486 | 0.00080954 | not run | -25.3% over seeds [0, 1, 2] | | | | 0.000685 / 0.000774 | | |
largest difference between an export and its training log at the best epoch: 0.00e+00

### 35 bars, zip order, MOMENT init hf, 10 epochs
paper: text removed 0.00074, full 0.0004886
| seed | full retrained | text removed | text removed, contrastive kept | full vs text removed | paired z by example / by date | examples where full is better | best epoch full / removed | best validation MSE full / removed | repeat-last-bar, same examples | released checkpoint, same examples |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.02583358 | 0.00866104 | not run | +198.3% | +11.01 / +10.87 | 27.5% | 9 / 8 | 0.024320 / 0.007863 | 0.00031692 | 0.00047297 |
| mean | 0.02583358 | 0.00866104 | not run | +198.3% over seeds [0] | | | | 0.024320 / 0.007863 | | |
largest difference between an export and its training log at the best epoch: 0.00e+00

### 35 bars, sorted order, MOMENT init stage1, 10 epochs
paper: text removed 0.00074, full 0.0004886
| seed | full retrained | text removed | text removed, contrastive kept | full vs text removed | paired z by example / by date | examples where full is better | best epoch full / removed | best validation MSE full / removed | repeat-last-bar, same examples | released checkpoint, same examples |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.04324772 | 0.01549863 | not run | +179.0% | +9.37 / +8.87 | 27.5% | 10 / 10 | 0.049796 / 0.015793 | 0.00021718 | 0.00037219 |
| 1 | 0.01749337 | 0.01287358 | not run | +35.9% | +2.58 / +2.58 | 41.3% | 8 / 9 | 0.019783 / 0.013338 | 0.00021718 | 0.00037219 |
| 2 | 0.00637557 | 0.00381899 | not run | +66.9% | +6.04 / +5.69 | 43.3% | 8 / 10 | 0.007289 / 0.005532 | 0.00021718 | 0.00037219 |
| mean | 0.02237222 | 0.01073040 | not run | +108.5% over seeds [0, 1, 2] | | | | 0.025623 / 0.011554 | | |
largest difference between an export and its training log at the best epoch: 0.00e+00

### 70 bars, zip order, MOMENT init stage1, 10 epochs
paper: text removed 0.0034, full 0.0006478
| seed | full retrained | text removed | text removed, contrastive kept | full vs text removed | paired z by example / by date | examples where full is better | best epoch full / removed | best validation MSE full / removed | repeat-last-bar, same examples | released checkpoint, same examples |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.02213389 | 0.01390622 | not run | +59.2% | +10.29 / +10.03 | 39.7% | 10 / 10 | 0.021253 / 0.011829 | 0.00035484 | 0.00063260 |
| 1 | 0.02236996 | 0.01436064 | not run | +55.8% | +7.67 / +7.56 | 37.4% | 9 / 10 | 0.019604 / 0.012187 | 0.00035484 | 0.00063260 |
| 2 | 0.00521057 | 0.01270970 | not run | -59.0% | -8.56 / -8.01 | 67.5% | 10 / 9 | 0.004672 / 0.010262 | 0.00035484 | 0.00063260 |
| mean | 0.01657148 | 0.01365886 | not run | +21.3% over seeds [0, 1, 2] | | | | 0.015176 / 0.011426 | | |
largest difference between an export and its training log at the best epoch: 0.00e+00

### 70 bars, zip order, MOMENT init stage1, shuffled split, 10 epochs
paper: text removed 0.0034, full 0.0006478
| seed | full retrained | text removed | text removed, contrastive kept | full vs text removed | paired z by example / by date | examples where full is better | best epoch full / removed | best validation MSE full / removed | repeat-last-bar, same examples | released checkpoint, same examples |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.00186075 | 0.00056843 | not run | +227.3% | +8.93 / +8.24 | 24.3% | 7 / 7 | 0.001732 / 0.000728 | 0.00037478 | 0.00062536 |
| 1 | 0.00076645 | 0.00076104 | not run | +0.7% | -0.15 / -0.15 | 56.7% | 10 / 10 | 0.000703 / 0.000788 | 0.00045403 | 0.00072169 |
| 2 | 0.00125576 | 0.00086347 | not run | +45.4% | +5.13 / +5.13 | 31.8% | 4 / 9 | 0.001189 / 0.000834 | 0.00040015 | 0.00057282 |
| mean | 0.00129432 | 0.00073098 | not run | +77.1% over seeds [0, 1, 2] | | | | 0.001208 / 0.000784 | | |
largest difference between an export and its training log at the best epoch: 0.00e+00

### 70 bars, zip order, MOMENT init hf, 10 epochs
paper: text removed 0.0034, full 0.0006478
| seed | full retrained | text removed | text removed, contrastive kept | full vs text removed | paired z by example / by date | examples where full is better | best epoch full / removed | best validation MSE full / removed | repeat-last-bar, same examples | released checkpoint, same examples |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.03487527 | 0.00608295 | not run | +473.3% | +11.98 / +11.53 | 6.2% | 9 / 10 | 0.026080 / 0.005085 | 0.00035484 | 0.00063260 |
| mean | 0.03487527 | 0.00608295 | not run | +473.3% over seeds [0] | | | | 0.026080 / 0.005085 | | |
largest difference between an export and its training log at the best epoch: 0.00e+00

### 140 bars, zip order, MOMENT init stage1, 10 epochs
paper: text removed 0.0012, full 0.0010756
| seed | full retrained | text removed | text removed, contrastive kept | full vs text removed | paired z by example / by date | examples where full is better | best epoch full / removed | best validation MSE full / removed | repeat-last-bar, same examples | released checkpoint, same examples |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.00708478 | 0.00649351 | not run | +9.1% | +1.74 / +1.73 | 52.1% | 10 / 10 | 0.005731 / 0.005628 | 0.00059425 | 0.00086787 |
| 1 | 0.01101505 | 0.00635486 | not run | +73.3% | +5.14 / +5.07 | 24.9% | 10 / 9 | 0.008894 / 0.005744 | 0.00059425 | 0.00086787 |
| 2 | 0.00698057 | 0.01540142 | not run | -54.7% | -6.68 / -6.33 | 74.1% | 9 / 9 | 0.006693 / 0.012347 | 0.00059425 | 0.00086787 |
| mean | 0.00836013 | 0.00941659 | not run | -11.2% over seeds [0, 1, 2] | | | | 0.007106 / 0.007906 | | |
largest difference between an export and its training log at the best epoch: 0.00e+00

### 140 bars, zip order, MOMENT init stage1, shuffled split, 10 epochs
paper: text removed 0.0012, full 0.0010756
| seed | full retrained | text removed | text removed, contrastive kept | full vs text removed | paired z by example / by date | examples where full is better | best epoch full / removed | best validation MSE full / removed | repeat-last-bar, same examples | released checkpoint, same examples |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.00101202 | 0.00125441 | not run | -19.3% | -1.56 / -1.28 | 42.6% | 10 / 10 | 0.001209 / 0.001345 | 0.00059908 | 0.00090060 |
| 1 | 0.00122476 | 0.00128362 | not run | -4.6% | -0.89 / -0.89 | 50.2% | 9 / 9 | 0.001050 / 0.001068 | 0.00082642 | 0.00124323 |
| 2 | 0.00277802 | 0.00223325 | not run | +24.4% | +4.13 / +4.04 | 41.0% | 6 / 4 | 0.002270 / 0.001940 | 0.00075658 | 0.00123405 |
| mean | 0.00167160 | 0.00159043 | not run | +5.1% over seeds [0, 1, 2] | | | | 0.001510 / 0.001451 | | |
largest difference between an export and its training log at the best epoch: 0.00e+00

### 140 bars, zip order, MOMENT init hf, 10 epochs
paper: text removed 0.0012, full 0.0010756
| seed | full retrained | text removed | text removed, contrastive kept | full vs text removed | paired z by example / by date | examples where full is better | best epoch full / removed | best validation MSE full / removed | repeat-last-bar, same examples | released checkpoint, same examples |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.00886450 | 0.00576416 | not run | +53.8% | +5.66 / +5.51 | 36.1% | 9 / 10 | 0.007232 / 0.004891 | 0.00059425 | 0.00086787 |
| mean | 0.00886450 | 0.00576416 | not run | +53.8% over seeds [0] | | | | 0.007232 / 0.004891 | | |
largest difference between an export and its training log at the best epoch: 0.00e+00

## 3. Shuffled pairs by date overlap (lead's `overlap_table.py`, means over examples)

| horizon | seed | part | n | full, mean over examples | text removed | full vs text removed | paired z by date | examples where full is better | repeat-last-bar |
|---|---|---|---|---|---|---|---|---|---|
| 35 | 0 | all test examples | 305 | 0.00085899 | 0.00052897 | +62.4% | +3.75 | 36.1% | 0.00031528 |
| 35 | 0 | date also in train | 43 | 0.00101115 | 0.00071821 | +40.8% | +1.34 | 23.3% | 0.00040962 |
| 35 | 0 | date not in train | 262 | 0.00083402 | 0.00049791 | +67.5% | +3.50 | 38.2% | 0.00029980 |
| 35 | 1 | all test examples | 305 | 0.00043096 | 0.00092275 | -53.3% | -3.19 | 57.0% | 0.00032353 |
| 35 | 1 | date also in train | 40 | 0.00042885 | 0.00086211 | -50.3% | -1.11 | 60.0% | 0.00042487 |
| 35 | 1 | date not in train | 265 | 0.00043127 | 0.00093190 | -53.7% | -2.99 | 56.6% | 0.00030823 |
| 35 | 2 | all test examples | 305 | 0.00049923 | 0.00087956 | -43.2% | -4.35 | 56.1% | 0.00034372 |
| 35 | 2 | date also in train | 52 | 0.00047399 | 0.00087855 | -46.0% | -2.80 | 55.8% | 0.00037776 |
| 35 | 2 | date not in train | 253 | 0.00050441 | 0.00087976 | -42.7% | -3.71 | 56.1% | 0.00033672 |
| 35 | mean of 3 seeds | all test examples | | 0.00059639 | 0.00077709 | -23.3% | | | 0.00032751 |
| 35 | mean of 3 seeds | date also in train | | 0.00063800 | 0.00081962 | -22.2% | | | 0.00040409 |
| 35 | mean of 3 seeds | date not in train | | 0.00058990 | 0.00076986 | -23.4% | | | 0.00031491 |
| 70 | 0 | all test examples | 305 | 0.00184248 | 0.00056475 | +226.2% | +8.24 | 24.3% | 0.00037413 |
| 70 | 0 | date also in train | 43 | 0.00235155 | 0.00060820 | +286.6% | +3.83 | 20.9% | 0.00044565 |
| 70 | 0 | date not in train | 262 | 0.00175893 | 0.00055761 | +215.4% | +7.31 | 24.8% | 0.00036240 |
| 70 | 1 | all test examples | 305 | 0.00070894 | 0.00071678 | -1.1% | -0.15 | 56.7% | 0.00041671 |
| 70 | 1 | date also in train | 40 | 0.00094996 | 0.00080891 | +17.4% | +0.82 | 57.5% | 0.00062589 |
| 70 | 1 | date not in train | 265 | 0.00067256 | 0.00070287 | -4.3% | -0.57 | 56.6% | 0.00038513 |
| 70 | 2 | all test examples | 305 | 0.00126252 | 0.00085896 | +47.0% | +5.13 | 31.8% | 0.00040280 |
| 70 | 2 | date also in train | 52 | 0.00124296 | 0.00103482 | +20.1% | +1.01 | 48.1% | 0.00048935 |
| 70 | 2 | date not in train | 253 | 0.00126653 | 0.00082282 | +53.9% | +5.24 | 28.5% | 0.00038501 |
| 70 | mean of 3 seeds | all test examples | | 0.00127131 | 0.00071349 | +78.2% | | | 0.00039788 |
| 70 | mean of 3 seeds | date also in train | | 0.00151482 | 0.00081731 | +85.3% | | | 0.00052030 |
| 70 | mean of 3 seeds | date not in train | | 0.00123268 | 0.00069443 | +77.5% | | | 0.00037751 |
| 140 | 0 | all test examples | 305 | 0.00101689 | 0.00126297 | -19.5% | -1.28 | 42.6% | 0.00060252 |
| 140 | 0 | date also in train | 46 | 0.00147431 | 0.00272437 | -45.9% | -1.97 | 56.5% | 0.00142879 |
| 140 | 0 | date not in train | 259 | 0.00093565 | 0.00100341 | -6.8% | -0.35 | 40.2% | 0.00045577 |
| 140 | 1 | all test examples | 305 | 0.00118918 | 0.00125180 | -5.0% | -0.89 | 50.2% | 0.00078518 |
| 140 | 1 | date also in train | 47 | 0.00177567 | 0.00148238 | +19.8% | +1.23 | 46.8% | 0.00144066 |
| 140 | 1 | date not in train | 258 | 0.00108233 | 0.00120980 | -10.5% | -1.79 | 50.8% | 0.00066577 |
| 140 | 2 | all test examples | 305 | 0.00270284 | 0.00218398 | +23.8% | +4.04 | 41.0% | 0.00075158 |
| 140 | 2 | date also in train | 45 | 0.00430740 | 0.00296921 | +45.1% | +3.64 | 31.1% | 0.00169533 |
| 140 | 2 | date not in train | 260 | 0.00242513 | 0.00204807 | +18.4% | +2.79 | 42.7% | 0.00058824 |
| 140 | mean of 3 seeds | all test examples | | 0.00163630 | 0.00156625 | +4.5% | | | 0.00071309 |
| 140 | mean of 3 seeds | date also in train | | 0.00251913 | 0.00239199 | +5.3% | | | 0.00152159 |
| 140 | mean of 3 seeds | date not in train | | 0.00148104 | 0.00142043 | +4.3% | | | 0.00056993 |

## 4. Text permutation (lead's `perm_table.py`)

| model | horizon | scheme | seed | MSE factual text | MSE permuted text | change | paired z | examples worse | forecast shift / factual MSE | text-removed arm, same examples |
|---|---|---|---|---|---|---|---|---|---|---|
| released | 35 | all | 0 | 0.00047297 | 0.00049186 | +3.99% | +0.71 | 51.5% | 0.234 |  |
| released | 35 | all | 1 | 0.00047297 | 0.00047463 | +0.35% | +0.10 | 50.2% | 0.216 |  |
| released | 35 | all | 2 | 0.00047297 | 0.00047964 | +1.41% | +0.25 | 46.2% | 0.256 |  |
| released | 35 | type | 0 | 0.00047297 | 0.00044136 | -6.68% | -1.16 | 45.6% | 0.204 |  |
| released | 35 | type | 1 | 0.00047297 | 0.00049153 | +3.92% | +0.79 | 49.2% | 0.184 |  |
| released | 35 | type | 2 | 0.00047297 | 0.00046574 | -1.53% | -0.30 | 47.9% | 0.152 |  |
| released | 70 | all | 0 | 0.00063260 | 0.00066258 | +4.74% | +0.70 | 49.8% | 0.194 |  |
| released | 70 | all | 1 | 0.00063260 | 0.00062559 | -1.11% | -0.23 | 53.4% | 0.198 |  |
| released | 70 | all | 2 | 0.00063260 | 0.00067143 | +6.14% | +0.88 | 55.7% | 0.200 |  |
| released | 70 | type | 0 | 0.00063260 | 0.00067128 | +6.12% | +1.07 | 52.1% | 0.157 |  |
| released | 70 | type | 1 | 0.00063260 | 0.00063871 | +0.97% | +0.23 | 50.5% | 0.137 |  |
| released | 70 | type | 2 | 0.00063260 | 0.00065722 | +3.89% | +0.55 | 51.8% | 0.145 |  |
| released | 140 | all | 0 | 0.00086787 | 0.00090860 | +4.69% | +1.06 | 54.4% | 0.131 |  |
| released | 140 | all | 1 | 0.00086787 | 0.00091404 | +5.32% | +1.64 | 53.1% | 0.107 |  |
| released | 140 | all | 2 | 0.00086787 | 0.00091451 | +5.37% | +1.78 | 51.1% | 0.119 |  |
| released | 140 | type | 0 | 0.00086787 | 0.00091864 | +5.85% | +1.88 | 50.5% | 0.065 |  |
| released | 140 | type | 1 | 0.00086787 | 0.00094114 | +8.44% | +2.93 | 55.7% | 0.068 |  |
| released | 140 | type | 2 | 0.00086787 | 0.00093771 | +8.05% | +2.30 | 50.5% | 0.059 |  |
| retrained, shuffled split | 35 | all | 0 | 0.00086137 | 0.00077873 | -9.59% | -1.78 | 46.9% | 0.259 | 0.00055255 |
| retrained, shuffled split | 35 | all | 1 | 0.00045417 | 0.00044831 | -1.29% | -0.28 | 48.9% | 0.149 | 0.00098505 |
| retrained, shuffled split | 35 | all | 2 | 0.00049905 | 0.00052494 | +5.19% | +0.99 | 49.8% | 0.203 | 0.00089102 |
| retrained, shuffled split | 35 | type | 0 | 0.00086137 | 0.00089646 | +4.07% | +0.68 | 53.1% | 0.199 | 0.00055255 |
| retrained, shuffled split | 35 | type | 1 | 0.00045417 | 0.00048035 | +5.77% | +1.83 | 51.5% | 0.138 | 0.00098505 |
| retrained, shuffled split | 35 | type | 2 | 0.00049905 | 0.00047425 | -4.97% | -1.07 | 46.6% | 0.175 | 0.00089102 |
| retrained, shuffled split | 70 | all | 0 | 0.00186075 | 0.00196196 | +5.44% | +1.04 | 46.9% | 0.126 | 0.00056843 |
| retrained, shuffled split | 70 | all | 1 | 0.00076645 | 0.00075086 | -2.03% | -0.46 | 49.8% | 0.092 | 0.00076104 |
| retrained, shuffled split | 70 | all | 2 | 0.00125576 | 0.00131564 | +4.77% | +1.11 | 53.8% | 0.164 | 0.00086347 |
| retrained, shuffled split | 70 | type | 0 | 0.00186075 | 0.00181455 | -2.48% | -0.65 | 46.6% | 0.105 | 0.00056843 |
| retrained, shuffled split | 70 | type | 1 | 0.00076645 | 0.00073589 | -3.99% | -0.96 | 46.2% | 0.076 | 0.00076104 |
| retrained, shuffled split | 70 | type | 2 | 0.00125576 | 0.00125346 | -0.18% | -0.00 | 47.9% | 0.103 | 0.00086347 |
| retrained, shuffled split | 140 | all | 0 | 0.00101202 | 0.00099479 | -1.70% | -0.67 | 50.5% | 0.077 | 0.00125441 |
| retrained, shuffled split | 140 | all | 1 | 0.00122476 | 0.00127054 | +3.74% | +1.46 | 53.8% | 0.049 | 0.00128362 |
| retrained, shuffled split | 140 | all | 2 | 0.00277802 | 0.00279970 | +0.78% | +0.64 | 48.9% | 0.023 | 0.00223325 |
| retrained, shuffled split | 140 | type | 0 | 0.00101202 | 0.00097912 | -3.25% | -1.63 | 51.1% | 0.051 | 0.00125441 |
| retrained, shuffled split | 140 | type | 1 | 0.00122476 | 0.00123481 | +0.82% | +0.25 | 53.1% | 0.035 | 0.00128362 |
| retrained, shuffled split | 140 | type | 2 | 0.00277802 | 0.00278569 | +0.28% | +0.08 | 44.9% | 0.016 | 0.00223325 |

## 5. Released checkpoints by split, and random 20 percent draws (lead's `member_table.py`)

| horizon | split | event type | n | model MSE | repeat-last-bar MSE | ratio of means | median per-example ratio |
|---|---|---|---|---|---|---|---|
| 35 | train | all | 916 | 0.00042623 | 0.00032158 | 1.325 | 2.340 |
| 35 | train | 1 | 632 | 0.00045527 | 0.00034091 | 1.335 | 2.380 |
| 35 | train | 2 | 196 | 0.00035001 | 0.00028841 | 1.214 | 1.833 |
| 35 | train | 3 | 88 | 0.00038744 | 0.00025662 | 1.510 | 2.876 |
| 35 | test | all | 305 | 0.00047901 | 0.00032206 | 1.487 | 3.400 |
| 35 | test | 3 | 106 | 0.00034496 | 0.00021856 | 1.578 | 4.137 |
| 35 | test | 4 | 125 | 0.00026643 | 0.00013276 | 2.007 | 4.749 |
| 35 | test | 5 | 74 | 0.00103010 | 0.00079008 | 1.304 | 1.908 |
| 35 | vali | all | 306 | 0.00040101 | 0.00027995 | 1.432 | 3.340 |
| 35 | vali | 5 | 120 | 0.00025627 | 0.00017347 | 1.477 | 2.938 |
| 35 | vali | 6 | 186 | 0.00049440 | 0.00034865 | 1.418 | 3.565 |
| 70 | train | all | 916 | 0.00057750 | 0.00039147 | 1.475 | 2.621 |
| 70 | train | 1 | 632 | 0.00060186 | 0.00041031 | 1.467 | 2.613 |
| 70 | train | 2 | 196 | 0.00054273 | 0.00035257 | 1.539 | 2.506 |
| 70 | train | 3 | 88 | 0.00047997 | 0.00034284 | 1.400 | 3.518 |
| 70 | test | all | 305 | 0.00064245 | 0.00036060 | 1.782 | 3.628 |
| 70 | test | 3 | 106 | 0.00043346 | 0.00028025 | 1.547 | 4.208 |
| 70 | test | 4 | 125 | 0.00039312 | 0.00014485 | 2.714 | 5.066 |
| 70 | test | 5 | 74 | 0.00136297 | 0.00084014 | 1.622 | 2.086 |
| 70 | vali | all | 306 | 0.00047390 | 0.00033047 | 1.434 | 3.274 |
| 70 | vali | 5 | 120 | 0.00033311 | 0.00022256 | 1.497 | 3.633 |
| 70 | vali | 6 | 186 | 0.00056473 | 0.00040009 | 1.411 | 2.850 |
| 140 | train | all | 915 | 0.00099214 | 0.00067210 | 1.476 | 2.145 |
| 140 | train | 1 | 631 | 0.00099510 | 0.00068783 | 1.447 | 2.125 |
| 140 | train | 2 | 196 | 0.00096183 | 0.00063977 | 1.503 | 2.453 |
| 140 | train | 3 | 88 | 0.00103837 | 0.00063129 | 1.645 | 1.708 |
| 140 | test | all | 305 | 0.00087934 | 0.00060348 | 1.457 | 2.681 |
| 140 | test | 3 | 106 | 0.00076495 | 0.00045546 | 1.680 | 3.103 |
| 140 | test | 4 | 125 | 0.00050376 | 0.00031826 | 1.583 | 2.144 |
| 140 | test | 5 | 74 | 0.00167761 | 0.00129732 | 1.293 | 2.175 |
| 140 | vali | all | 306 | 0.00086087 | 0.00058480 | 1.472 | 2.590 |
| 140 | vali | 5 | 120 | 0.00065447 | 0.00056150 | 1.166 | 2.481 |
| 140 | vali | 6 | 186 | 0.00099403 | 0.00059983 | 1.657 | 2.674 |

| horizon | examples | released model, all examples | mean over random 20 percent draws | sd | 2.5th to 97.5th percentile | paper value | share of draws at or above paper | share of draws where model beats repeat-last-bar |
|---|---|---|---|---|---|---|---|---|
| 35 | 1527 | 0.00043172 | 0.00043189 | 0.00006161 | 0.00032533 to 0.00056235 | 0.0004886 | 0.179 | 0.0000 |
| 70 | 1527 | 0.00056971 | 0.00056896 | 0.00006868 | 0.00044638 to 0.00071179 | 0.0006478 | 0.133 | 0.0000 |
| 140 | 1526 | 0.00094327 | 0.00094499 | 0.00011877 | 0.00073037 to 0.00119338 | 0.0010756 | 0.140 | 0.0000 |

## 6. Lead's claims to check

Each claim names the section of this file that holds its numbers. "Paper" means arXiv 2502.04592v2: Table 2 for the full model (0.00048860, 0.00064780, 0.0010756 at 35, 70, 140 bars) and Table 3 for the text-removed model (0.00074, 0.00340, 0.00120). These paper values are copied, not reproduced.

State of the runs when this file was written
- Finished with a saved export: 33 README-protocol training runs, 18 shuffled-split training runs, the released-checkpoint evaluations and all permutation runs.
- Still running: the six 30-epoch runs (`..._e30`). They have no export. Only claim K12 concerns them, on the epochs printed so far.

K1. README protocol, section 2 (zip order, stage-1 MOMENT, 10 epochs, seeds 0 to 2)
- The retrained full arm scores 6.5 to 35 times the paper's Table 2 value and the retrained text-removed arm 3.7 to 15 times the paper's Table 3 value, over all three horizons.
- Each of these 18 runs is 11 to 63 times above the repeat-last-bar forecast on the same examples.
- At every horizon the text-removed arm is ahead in seeds 0 and 1 and the full arm is ahead in seed 2.

K2. Variants under the README protocol, section 2
- Public MOMENT weights (`hf`, seed 0): the text-removed arm is ahead at all three horizons, by 54 to 473 percent.
- Sorted listing order at 35 bars: the text-removed arm is ahead in all three seeds, by 36 to 179 percent.
- The ablation with the contrastive term kept (`notextcl`, 35 bars) gives 0.00532 to 0.01410.

K3. Shuffled split, sections 1 and 2
- With `--shuffle` and a fixed seed the same code and data bring all 18 runs to between 0.00045 and 0.00278 in 10 epochs, against 0.0052 to 0.0224 for the 18 README-protocol runs of K1.
- The full arm lies between 0.93 and 2.9 times the paper's value for its horizon. The text-removed arm lies between 0.75 and 1.9 times the paper's value at 35 and 140 bars and between 0.17 and 0.25 times at 70 bars.

K4. Direction of the arm difference under the shuffled split, section 2, read by the rule in SPEC amendment A6
- 35 bars: the full arm is below the text-removed arm in seeds 1 and 2 (z by date -3.19 and -4.35) and above it in seed 0 (+3.75). Not determined by three seeds.
- 70 bars: on upstream's batch-mean aggregate the text-removed arm is below the full arm in all three seeds (+227.3, +0.7 and +45.4 percent), which the rule calls "contradicts". In seed 1 the arms are level: z -0.15, and the plain mean over examples has the opposite sign (-1.1 percent).
- 140 bars: the full arm is below in seeds 0 and 1 (z -1.28 and -0.89) and above in seed 2 (+4.04). Not determined by three seeds.
- Over the nine horizon and seed pairs the full arm is ahead in 4 on upstream's aggregate. Beyond two standard errors (grouped by date) it is ahead in 2 and behind in 4.

K5. The paper's text-removed value at 70 bars (0.00340) is 3.9 to 6.0 times above our shuffled text-removed arm and 3.7 to 4.2 times below our README-protocol text-removed arm.

K6. Date overlap, section 3
- 40 to 52 of the 305 test examples per shuffled split share their announcement date with a train example (45 to 47 at 140 bars).
- The arm difference has the same sign on both parts in 7 of the 9 pairs. It differs in 70 bars seed 1 and 140 bars seed 1, the two pairs where the arms are level on all examples.
- On the part whose dates are not in train the difference is +67.5, -53.7, -42.7 percent at 35 bars, +215.4, -4.3, +53.9 at 70 bars and -6.8, -10.5, +18.4 at 140 bars. By the A6 rule none of the three horizons is determined on that part.

K7. Wrong-text check on our own shuffled full checkpoints, section 4 ("retrained, shuffled split")
- Each retrained shuffled full checkpoint is scored on its own test set with every example given another test example's announcement (any type, and same type). Over the 18 evaluations the batch-mean MSE changes by -9.6 to +5.8 percent, the paired z stays between -1.78 and +1.83, and 45 to 54 percent of the examples get worse.
- The change is negative in 9 evaluations and positive in 9.
- The forecast itself does move with the text: the mean squared shift is 14 to 26 percent of the factual squared error at 35 bars, 8 to 16 percent at 70 bars and 2 to 8 percent at 140 bars.
- In the seven horizon and seed pairs where the two arms differ by more than 5 percent, the absolute gap between the arms is 3.7 to 25 times the absolute change from the wrong text on the same examples. In the two level pairs (70 bars seed 1, 140 bars seed 1) both are small.

K8. Repeat-last-bar, section 1: no run in this file, retrained or released, factual or permuted, has a lower batch-mean MSE than the repeat-last-bar forecast on the same examples.

K9. Instability within a run (from the training logs, not in the tables above)
- The test MSE printed over epochs 7 to 10 ranges from 0.00048 to 0.00099 for `t35_full_zip_s2_stage1_shuf`, from 0.00089 to 0.00211 for `t35_notext_zip_s1_stage1_shuf` and from 0.00121 to 0.00318 for `t70_full_zip_s2_stage1_shuf`.
- So one run's test error moves between late epochs by as much as the two arms differ.

K10. Released checkpoints, section 5
- On the README split the released 35-bar model's ratio to the repeat-last-bar forecast is 1.33 on train, 1.49 on test and 1.43 on validation. There is no train-against-test gap of the kind a held-out test set would show.
- Over 20,000 random 20 percent draws of all examples the released models average 0.000432, 0.000569 and 0.000945. The share of draws at or above the paper's value is 0.18, 0.13 and 0.14. In no draw does the model beat the repeat-last-bar forecast.

K11. Upstream history (read-only git in the codebase)
- At upstream's first code commit `21ab5f4` `train.py` and `test.py` set `shuffle = True` with no seed, and `data/dataloader.py` shuffles the event list before the positional 60/20/20 split.
- At the pinned commit `bd31b0c` shuffling is a command-line option that is off by default, and the README command does not pass it.

K12. Determinism: each 30-epoch run prints the same validation and test MSE as the 10-epoch run of the same arm and seed over epochs 1 to 10.

K13. Export against log: in all 51 training runs with an export the export's batch-mean MSE equals the test MSE that the training log prints at the best-validation epoch.

K14. Released checkpoints with permuted texts, section 4 ("released"): the MSE changes by -6.7 to +4.0 percent at 35 bars, -1.1 to +6.1 percent at 70 bars and +4.7 to +8.4 percent at 140 bars.
