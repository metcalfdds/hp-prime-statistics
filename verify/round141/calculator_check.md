# Round 141: the 65 programs on the Virtual Calculator (25 and 28 December 2026)

HP Prime Virtual Calculator for Windows 2.4.2 (build 2026-09-09, software revision 15751); five calculators side by side, each program alone on a factory-clean calculator, the file being the one of starter pack v54's first pass. Two passes:

1. **The files of the downloads: Check, and nothing run.** The Program Catalog, Edit, Check; a photograph of the verdict; Home; the calculator closed; the file it wrote back kept. That file, with the calculator's compiled block, is the one in starter pack v54 and in the Prime Loader v3y (`checked_sha256.txt` has each file's SHA-256, and `compare_downloads.py` holds the pack to it).
2. **The first screens.** Check again, then the program run from the catalog and its first screen photographed. The files of this pass were thrown away. (This pass was made first, and its files went into a first build of the pack; that build was thrown away too, because earlier rounds' rule is that nothing has been run on a file of the downloads, and a file that has been run is larger: SampleLab's was 259,836 bytes after a run and 247,972 after Check alone.)

`read_pictures.py` read the 130 photographs (`pictures.json`): the verdict box of every Check of pass 1 is the box that says "No errors in the program", pixel for pixel (so was every one of pass 2), and the approved line stands on every first screen. Where a program draws it as one text in the small font, its letters are the same shape, pixel for pixel, as on the reference screen, which a person read. The 65 first screens are in `first_screens_1.png` to `first_screens_5.png`, in the order of this table, three to a row; all 65 were looked at.

The passes were made on 25 December. ResampLab's file changed on 28 December (the README says why), so both passes were made again for it that day, alone on a factory-clean calculator; its row gives that day's times and sizes, and its first screen in the sheet is the new photograph.

| Program | Calculator | Time | Bytes sent | Bytes written back | Check | First screen (pass 2): calculator, time | The line on the first screen |
|---|---|---|---|---|---|---|---|
| AgreeLab_beta_ver09 | 1 | 00:47:41 | 283,950 | 312,798 | No errors in the program | 1, 00:13:01 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| AnovaLab_beta_ver11 | 2 | 00:47:55 | 450,748 | 492,348 | No errors in the program | 2, 00:13:07 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| BayesLab_beta_ver07 | 3 | 00:47:50 | 186,898 | 202,482 | No errors in the program | 3, 00:13:12 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| BayesTree_beta_ver11 | 4 | 00:48:05 | 372,022 | 381,740 | No errors in the program | 4, 00:13:16 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| BenfordLab_beta_ver06 | 5 | 00:47:59 | 115,106 | 123,586 | No errors in the program | 5, 00:13:22 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| BiNorm3D_beta_ver08 | 1 | 00:48:09 | 177,624 | 192,776 | No errors in the program | 1, 00:13:39 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| BurrLab_beta_ver11 | 2 | 00:48:20 | 450,278 | 512,508 | No errors in the program | 2, 00:13:46 | "Teaching aid only. Not validated for clinical," from dot 6.0 to 206.0 (the runner: 6 to 207); "forensic or legal use. Do not rely on its" from dot 6.0 to 184.0 (the runner: 6 to 185) |
| CentralLimit_beta_ver11 | 4 | 00:48:39 | 299,240 | 314,608 | No errors in the program | 4, 00:13:57 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| CheckLab_beta_ver05 | 5 | 00:48:25 | 91,952 | 100,216 | No errors in the program | 5, 00:14:03 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| ChiTable_beta_ver07 | 1 | 00:48:34 | 399,652 | 421,860 | No errors in the program | 1, 00:14:16 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| CICatcher_beta_ver07 | 3 | 00:48:15 | 220,334 | 236,494 | No errors in the program | 3, 00:13:52 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| CoinLab_beta_ver06 | 2 | 00:48:55 | 97,100 | 107,236 | No errors in the program | 2, 00:14:24 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| ConfoundLab_beta_ver06 | 3 | 00:48:44 | 92,484 | 103,672 | No errors in the program | 3, 00:14:29 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| CorrLab_beta_ver06 | 4 | 00:49:10 | 104,104 | 115,104 | No errors in the program | 4, 00:14:38 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| DataLoad_beta_ver07 | 1 | 00:49:05 | 118,864 | 125,560 | No errors in the program | 1, 00:14:57 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| DescribeLab_beta_ver06 | 2 | 00:49:19 | 223,078 | 239,374 | No errors in the program | 2, 00:15:01 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| DesignChooser_beta_ver05 | 3 | 00:49:14 | 80,002 | 85,778 | No errors in the program | 3, 00:15:07 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| DiceLab_beta_ver10 | 4 | 00:49:45 | 94,694 | 103,598 | No errors in the program | 4, 00:15:19 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| DNAMixLR_beta_ver11 | 5 | 00:48:51 | 365,252 | 381,956 | No errors in the program | 5, 00:14:43 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| DrugSampLab_beta_ver06 | 5 | 00:49:26 | 269,648 | 290,744 | No errors in the program | 5, 00:15:24 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| EpiStats_beta_ver10 | 1 | 00:49:36 | 646,626 | 675,574 | No errors in the program | 1, 00:15:34 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| ErrorRate_beta_ver09 | 2 | 00:49:55 | 257,594 | 284,374 | No errors in the program | 2, 00:15:39 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| FDAES_beta_ver09 | 3 | 00:49:40 | 590,332 | 597,828 | No errors in the program | 3, 00:15:56 | "Teaching aid only. Not validated" from dot 6.0 to 174.0 (the runner: 6 to 175); "for clinical, forensic or legal use." from dot 6.0 to 176.0 (the runner: 6 to 177) |
| FinanceLab_beta_ver19 | 4 | 00:50:24 | 651,020 | 692,052 | No errors in the program | 4, 00:16:09 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| FishLab_beta_ver08 | 5 | 00:50:03 | 96,942 | 105,782 | No errors in the program | 5, 00:16:13 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| FitCheck_beta_ver11 | 1 | 00:50:14 | 441,860 | 476,340 | No errors in the program | 1, 00:16:24 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| GaltonBoard_beta_ver08 | 2 | 00:50:19 | 242,998 | 264,290 | No errors in the program | 2, 00:16:20 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| GlassLab_beta_ver08 | 3 | 00:50:10 | 234,548 | 255,956 | No errors in the program | 3, 00:16:36 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| GraphLab_beta_ver05 | 4 | 00:50:50 | 63,920 | 69,880 | No errors in the program | 4, 00:16:45 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| HotSpotLab_beta_ver06 | 5 | 00:50:29 | 76,430 | 84,374 | No errors in the program | 5, 00:17:03 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| IDLab_beta_ver06 | 1 | 00:50:41 | 133,454 | 143,766 | No errors in the program | 1, 00:17:20 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| LineupLab_beta_ver06 | 3 | 00:50:34 | 142,608 | 157,464 | No errors in the program | 3, 00:17:14 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| LRLab_beta_ver07 | 2 | 00:50:44 | 201,660 | 218,092 | No errors in the program | 2, 00:17:09 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| MeasureLab_beta_ver05 | 4 | 00:51:19 | 83,572 | 93,036 | No errors in the program | 4, 00:17:27 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| MetaLab_beta_ver05 | 5 | 00:50:58 | 208,306 | 222,266 | No errors in the program | 5, 00:17:41 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| MontyLab_beta_ver05 | 1 | 00:51:07 | 92,764 | 101,820 | No errors in the program | 1, 00:18:08 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| NetLab_beta_ver07 | 2 | 00:51:11 | 134,170 | 145,698 | No errors in the program | 2, 00:17:52 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| NetworkLab_beta_ver05 | 3 | 00:51:01 | 73,422 | 80,566 | No errors in the program | 3, 00:17:57 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| Norm3_beta_ver07 | 4 | 00:51:47 | 131,836 | 134,020 | No errors in the program | 4, 00:18:03 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| NormExplorer_beta_ver07 | 5 | 00:51:23 | 413,100 | 435,545 | No errors in the program | 5, 00:18:21 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| OCLab_beta_ver07 | 1 | 00:51:32 | 180,550 | 194,046 | No errors in the program | 1, 00:19:03 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| PhotoGramLab_beta_ver03 | 2 | 00:51:41 | 291,006 | 314,862 | No errors in the program | 2, 00:18:42 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| PowerViz_beta_ver07 | 3 | 00:51:27 | 397,668 | 417,271 | No errors in the program | 3, 00:18:46 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| ProfileLab_beta_ver06 | 4 | 00:52:29 | 203,236 | 220,780 | No errors in the program | 4, 00:18:51 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| RankLab_beta_ver11 | 2 | 00:52:11 | 496,866 | 533,218 | No errors in the program | 2, 00:19:31 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| RateLab_beta_ver06 | 3 | 00:51:57 | 75,352 | 83,136 | No errors in the program | 3, 00:19:22 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| RegressLab_beta_ver07 | 4 | 00:52:52 | 208,018 | 225,410 | No errors in the program | 4, 00:19:40 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| ResampLab_beta_ver10 | 1 | 28 Dec, 11:23:02 | 281,628 | 309,652 | No errors in the program | 2, 28 Dec, 11:28:38 | "Teaching aid only. Not validated for" from dot 12.0 to 174.0 (the runner: 12 to 174); "clinical, forensic or legal use. Do not rely" from dot 13.0 to 201.0 (the runner: 12 to 201) |
| RiskLab_beta_ver07 | 1 | 00:52:33 | 289,086 | 315,702 | No errors in the program | 1, 00:20:33 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| RRLab_beta_ver06 | 5 | 00:51:51 | 74,280 | 82,264 | No errors in the program | 5, 00:18:57 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| RTMLab_beta_ver06 | 1 | 00:52:03 | 69,880 | 77,648 | No errors in the program | 1, 00:19:44 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| SampDist_beta_ver06 | 2 | 00:52:37 | 193,320 | 197,528 | No errors in the program | 2, 00:20:08 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| SampleLab_beta_ver06 | 3 | 00:52:24 | 229,108 | 247,972 | No errors in the program | 3, 00:23:37 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| ScatterLab_beta_ver09 | 4 | 00:53:29 | 262,496 | 283,512 | No errors in the program | 4, 00:20:15 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| SeriesLab_beta_ver06 | 5 | 00:52:42 | 65,338 | 72,730 | No errors in the program | 5, 00:20:27 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| StatDist_beta_ver10 | 1 | 00:52:58 | 504,208 | 526,600 | No errors in the program | 1, 00:21:11 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| StudRange_beta_ver09 | 2 | 00:53:06 | 270,408 | 307,560 | No errors in the program | 2, 00:20:48 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| SurvLab_beta_ver07 | 3 | 00:53:01 | 249,066 | 272,546 | No errors in the program | 3, 00:21:17 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| TankLab_beta_ver06 | 2 | 00:53:35 | 102,132 | 111,276 | No errors in the program | 2, 00:21:30 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| TDist3D_beta_ver09 | 4 | 00:53:52 | 126,394 | 139,786 | No errors in the program | 4, 00:20:57 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| TestChooser_beta_ver10 | 3 | 00:53:25 | 185,242 | 195,786 | No errors in the program | 3, 00:22:00 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| TippettLab_beta_ver07 | 4 | 00:54:30 | 162,152 | 176,848 | No errors in the program | 4, 00:21:36 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| TrendTest_beta_ver08 | 5 | 00:53:39 | 257,164 | 271,644 | No errors in the program | 5, 00:21:48 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| TTestLab_beta_ver09 | 1 | 00:53:19 | 268,754 | 284,489 | No errors in the program | 1, 00:22:05 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |
| TTestLabG_beta_ver08 | 5 | 00:53:12 | 262,598 | 277,851 | No errors in the program | 5, 00:21:06 | the reference shape, pixel for pixel (598 x 22 pixels), clear before and after |

65 programs; 0 with a fault. Not tried on a G1 or a G2.
