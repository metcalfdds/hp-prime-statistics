# Places in the calculator programs to change one day

Rounds 102 and 106 mended the web pages of the seventeen Labs. The calculator programs were not touched: a
change there needs a new version, a Check on the Virtual Calculator, new zip files and a new Prime Loader. This is the
list of the lines where a program says or does what was mended on its web page, as the round's readers found them in the
source. The line numbers are those of the versions of 21 December 2026. The letters and numbers in the last column (W1,
N1 ...) are the names of the mends in `page_fixes.json`. Most of these were read in the source, not run.

GoldbachLab, PerfectNumberLab, PrimeRaceLab, PrimeSpiralLab and TwinPrimeLab were rewritten in round 104. The list has been
compared with their new versions: four of its lines are mended there and are gone from it, the others carry their new line
numbers. The three lines marked "seen" come from the walk through the new versions on the Virtual Calculator.

## CipherLab1

| Line | Now | Why |
|---:|---|---|
| 11 | `// Part 1 of CipherLab. Three codes people once trusted, and what` | C1, in the opening comment: four codes, not three (the list just below it has the homophonic code as item 6). |
| 1084 | `okIn:=INPUT({{txtS,[2]}},"Type a Message",{"Text: "},{"Any words, up to 450 characters"});` | M1, if there is room: the help line does not say that any character not on a plain keyboard becomes a space (line 241 does it). |
| 1219 | `TEXTOUT_P("Over 37.7, the 5% line for 25 df: not English yet.",4,177,1,RGB(190,0,0));` | S2, N2: also shown at the right shift when a short message is a little unusual, while "Crack it" calls the same shift the winner; and the 5% line is 37.65 (here and in line 1880). |
| 2469 | `"and Enigma to 1918. All were broken long ago,",` | S10: with the next line it says that all were broken "in the open". Enigma was not: its breaking was a state secret until the 1970s. |
| 2522 | `"English 0.066; random letters 0.038."},` | N1. The table gives 0.0655, so 'English about 0.066', as on the page and in the notes. |
| 2577 | `"All three also need the sender and the reader",` | C1. The Lab has had four codes since version 1.01, and the homophonic code needs a shared key too: 'All four codes also need the sender and the reader'. |

## CipherLab2

| Line | Now | Why |
|---:|---|---|
| 1090 | `okIn:=INPUT({{txtS,[2]}},"Type a Message",{"Text: "},{"Any words, up to 450 characters"});` | M1: does not say that a character not on a plain keyboard becomes a space (C2Clean, line 461, does that). |
| 1803 | `TEXTOUT_P("At or under 37.7, the 5% line: like letters drawn from a hat.",4,177,1,RGB(0,120,0));` | N1: the 5% line is 37.65 (the program itself tests 37.65). |
| 1805 | `TEXTOUT_P("Over 37.7. Random letters do that 1 time in 20: try Runs.",4,177,1,RGB(190,0,0));` | N1: a chi-square printed as 37.7 is called "Over 37.7". |
| 1851 | `TEXTOUT_P("37.7, the 5% line",xx+3,32,1,RGB(0,120,0));` | N1: the label on the Runs chart. |
| 1870 | `TEXTOUT_P("Lowest "+C2FmtD(lowV,1)+", highest "+C2FmtD(highV,1)+", average "+C2FmtD(sumV/nR,1)+". Random letters: 25.",4,178,1,RGB(0,0,0));` | N3: a number that ends in exactly 5 can print low here too, but rarely: 23 of 3,305 such chi-squares in 12-digit decimals (t9; simulated, not run on the calculator). |

## CipherLab3

| Line | Now | Why |
|---:|---|---|
| 2091 | `IF oneR(1)==0 THEN perV:=oneR(4); timeS:="over "+C3MsF(c3Limit); END;` | B1: the race screen has a Limit key (line 2143) and is drawn again after it, so a finished race is labelled with the new limit. The result list keeps no limit. (Read, not run.) |
| 2121 | `TEXTOUT_P("No runner found p. A key stopped one of them early.",4,205,1,RGB(190,0,0));` | W2: up to three runners can be stopped; the line says one. |
| 2123 | `TEXTOUT_P("No runner found p in "+C3MsF(c3Limit)+". The key held.",4,205,1,RGB(190,0,0));` | B1: the same, in the verdict. |
| 2348 | `C3Note("Keys: PPL "+C3Fmt(C3Count(1))+", Python "+C3Fmt(C3Count(2))+" and "+C3Fmt(C3Count(3))+", CAS "+C3Fmt(C3Count(4))+".  Limit "+C3MsF(c3Limit)...` | B1: the line under the chart names the limit in force now, not the one the keys were timed with, once the limit has been changed on the race screen. |

## CipherLab4

| Line | Now | Why |
|---:|---|---|
| 1956 | `okIn:=INPUT({{txtS,[2]}},"Type a Message",{"Text: "},{"Any words, up to 450 characters"});` | M1: does not say that any other character becomes a space (C4Clean, L886). |
| 2603 | `TEXTOUT_P("A very small P, rare for coins. More data will tell: press More.",4,191,1,RGB(190,0,0));` | B1: also shown when the chart is full (94 changes a character, or 5,000). More then only answers 'All ... changes this chart can hold for this message are on it' (L2689-2690). |
| 2605 | `TEXTOUT_P("A P under 0.05. Fair coins do that 1 run in 20: see About.",4,191,1,RGB(190,0,0));` | N1: 1 test in 20, not 1 run in 20. A run has two tests, and one or both fall under 0.05 in 9% of runs of fair coins (1 in 11). |
| 2795 | `TEXTOUT_P(C4Fmt(c4RoomK)+" people: the probability that two share a birthday is "+C4Pct(C4RoomP(c4RoomK),1)+".",4,166,1,RGB(0,0,0));` | N3: for 73 to 80 people this prints 100.0%; the probability is 99.956% to 99.991%. The count of rooms (L2797) rounds the same way. |
| 3612 | `"pair has a probability of 1/365.",` | W2: a probability of what? Each pair shares a birthday with probability 1/365. |
| 3624 | `"each try has probability 1/2^b.",` | W2: a probability of what? Each try matches with probability 1/2^b. |

## CipherLab5

| Line | Now | Why |
|---:|---|---|
| 3856 | `okIn:=INPUT({{txtS,[2]}},"Type a Message",{"Text: "},{"Any words, up to 195 characters"});` | M1: does not say that a letter not on a plain keyboard becomes a space (C5Clean, line 1554). |
| 4130 | `TEXTOUT_P("The link: "+C5Fmt(DIM(C5_Link))+" characters as bytes: "+C5Fmt(4+cb+8*DIM(C5_Link))+" bits",4,20,1,c5HueD(2));` | N1: the number is 8 bits a character and 12 or 20 more for the kind and the count, which the words do not say. |
| 4131 | `TEXTOUT_P("The envelope: "+C5Fmt(DIM(C5_Digits))+" digits, 10 bits for each 3: "+C5Fmt(c5Mark2-c5Mark1)+" bits",4,31,1,c5HueD(3));` | N1: the number is 10 bits for each 3 digits and 14 or 16 more for the kind and the count, which the words do not say. |
| 4602 | `tS:="Scattered: "+C5Fmt(c5SnN(1))+" codes at each of 21 amounts. ";` | B3: after a run stopped by a key (line 4645: 'What was done is kept.') the later amounts have fewer codes than the first, so 'at each of 21 amounts' is false. |
| 4604 | `tS:=tS+"the model says "+C5FmtD(hmV,2)+"%.";` | B3: after 'has not crossed one half yet' (line 4603) the words 'the model says 1.17%' do not say what the percentage is of. |
| 4638 | `C5Note(C5Plural(c5Rounds," round")+": "+C5Fmt(c5SnN(1))+" codes an amount, "+C5Plural(SIZE(c5BrkL)," patch")+"."+wayS);` | B3: the same after a stopped run, in the note under the chart: 'codes an amount' is the count of the first amount only. |
| 4846 | `"and use one Patch of the same size. Read.",` | W3: with line 4845, 'Undo, and use one Patch of the same size.' Snow is 1% a press and Patch 5% (lines 4787 to 4789), so the sizes cannot be the same. |

## CollatzLab

| Line | Now | Why |
|---:|---|---|
| 236 | `TEXTOUT_P("Red: 3n+1 (odd)  Blue: n/2 (even)  "+lnTxt,4,204,1,RGB(60,60,60));` | W3: the screen explains red and blue but not the gray line (the starting value) nor the red square (the peak); only the comment in lines 181 and 182 does. |
| 277 | `TEXTOUT_P("Reached 1 after "+CLFmt(stepNo)+" steps.",8,70,2,RGB(0,0,0));` | W2: from start 2 it says 'Reached 1 after 1 steps.' |
| 393 | `tailTxt:="Mean > median: skewed right.";` | New fault 2: false for ranges such as 581 to 600 (mean 78.7, median 74, skewness −0.26). |
| 428 | `TEXTOUT_P(CLFmt(maxS)+" steps",8,46,1,RGB(90,90,90));` | W2: '1 steps' for the range 1 to 2 or 2 to 2. |
| 440 | `TEXTOUT_P("Tallest bar: "+CLFmt(bigCnt)+" numbers.  "+tailTxt,8,46,1,RGB(90,90,90));` | W2: 'Tallest bar: 1 numbers.' for small ranges such as 27 to 28. |

## EuclidLab

| Line | Now | Why |
|---:|---|---|
| 334 | `TEXTOUT_P("In lowest terms, a/b = "+ELFmt(numA/gVal)+"/"+ELFmt(numB/gVal),4,80,1,RGB(0,0,0));` | As N1: line 220 swaps the two numbers when a < b, so for a = 12, b = 18 the calculator prints a/b = 3/2 instead of 2/3. The two numbers must change places when swapped is 1. |
| 372 | `// two consecutive Fibonacci numbers: every quotient is 1, so the` | As W2, in a comment: the last quotient is 2. |
| 729 | `"3, 5, 8, 13, ..., where every quotient is 1",` | As W2, on the help page "The Worst Case": every quotient but the last is 1. |
| 762 | `"sequence: 9 steps, every quotient 1.",` | As W2, on the help page "Things to Try": 89 and 55 give 1 eight times and then 2; the calculator's own step list ends 9. 2 = 2 x 1 + 0. |
| 763 | `"Try 1,000,000 and 1: 1 step, 1 giant square.",` | The page is right ("a million squares in a row"): 1,000,000 = 1,000,000 x 1 + 0 cuts a strip into a million squares of side 1. Nothing giant. |

## FirstDigitLab

| Line | Now | Why |
|---:|---|---|
| 179 | `TEXTOUT_P("Working: counting "+BLFmt(howMany)+" leading digits...",8,110,2,RGB(0,0,0));` | W3: one number gives "counting 1 leading digits". |
| 301 | `TEXTOUT_P(" 0.015 marginal, above 0.015 nonconformity)",4,137,1,RGB(60,60,60));` | W1: no warning that these ranges are for large samples. A list of 300 numbers that follow the law gets "nonconformity" one time in three. |
| 303 | `TEXTOUT_P("Caution: the expected count for 9 is "+BLFmtD(smallE,1)+".",4,154,1,RGB(190,0,0));` | N1: with 109 numbers it says 5.0, and the next line says the test needs >= 5. Two decimals give 4.99. |
| 455 | `spanTxt:=srcTxt+": "+BLFmt(nUsed)+" values span "+BLFmtD(LOG(bigV/smallV),1)+" powers of 10";` | W3: one value gives "1 values span 0.0 powers of 10". |
| 497 | `noteTxt:="Simulated: "+BLFmt(nAmt)+" real-world style amounts";` | W3: one amount gives "1 real-world style amounts". |
| 499 | `noteTxt:="Simulated: "+BLFmt(nAmt)+" made-up amounts";` | W3: one amount gives "1 made-up amounts". |
| 557 | `"misfit; above 0.015 is nonconformity."},` | W1: the same, on the page "Finding Fraud". |

## GoldbachLab

| Line | Now | Why |
|---:|---|---|
| 185 | `// from 2 to n/2, with u = ln x and Simpson's rule on 40 strips.` | N1: the comment that goes with the 40 strips. |
| 192 | `hh:=(uB-uA)/40;` | N1: 40 strips. The estimate's last digit is wrong for 267 of the 9,998 even n from 6 to 20,000; the first is 1,986, shown as 63.6 where the formula gives 63.5495 (claims.py). |
| 194 | `FOR kk FROM 0 TO 40 DO` | N1: the same 40. |
| 196 | `IF kk==0 OR kk==40 THEN` | N1: the same 40. |
| 737 | `TEXTOUT_P(GDBFmt(maxC)+" pairs",8,46,1,RGB(90,90,90));` | W2: '1 pairs' when no number of the range has more than one pair, as From 4 To 8. |
| 806 | `"Computers have checked every even number",` | W1: with the two lines after it, it reads 'Computers have checked every even number up to 4 × 10^18, and every one has a pair'; 2 has none. Say 'every even number above 2'. |

## LogicLab

| Line | Now | Why |
|---:|---|---|
| 965 | `TEXTOUT_P("True in "+LLFmt(nT)+" of "+LLFmt(nR)+" rows",xEnd,72,1,RGB(0,0,0));` | W3's twin: with no letters (only 0 and 1) there is one row, and this says 'True in 1 of 1 rows'. |
| 1107 | `yPos:=LLText({"A and B have the same truth value in all "+LLFmt(nR)+" rows.","Either one can replace the other anywhere."},6,yPos,RGB(0,0,0));` | W3's twin: with no letters (only 0 and 1) there is one row, and this says 'in all 1 rows'. |
| 1109 | `yPos:=LLText(LLSplit("They differ in "+LLFmt(SIZE(diffL))+" of "+LLFmt(nR)+" rows: "+LLNums(diffL)+".",54),6,yPos,RGB(0,0,0));` | W3's twin: with no letters (only 0 and 1) there is one row, and this says 'They differ in 1 of 1 rows: 1.' |
| 1209 | `yPos:=LLText(LLSplit("Premises all true in "+LLFmt(nAll)+" of "+LLFmt(nR)+" rows.",21),xEnd,yPos+6,RGB(0,0,0));` | W3's twin: with no letters (only 0 and 1) there is one row, and this says 'Premises all true in 1 of 1 rows.' |
| 1231 | `yPos:=LLText({"Counterexample, row "+LLFmt(kk)+": "+asgS+".","Every premise is true there, but the","conclusion is false, so the form is not valid....` | W3's twin: with no letters (only 0 and 1) there is one row, asgS is empty, and this says 'Counterexample, row 1: .' with nothing after the colon. |
| 1724 | `"P <-> Q  P if and only if Q: same value",` | C1's twin: the keypad has tiles 0 and 1, but no screen says that 0 is false and 1 is true; only a comment does (line 41). This list of symbols is the place for it. Read in the source, not run on the calculator. |

## PerfectNumberLab

| Line | Now | Why |
|---:|---|---|
| 869 | `PNLBar({"Table","Patterns","","","Help","Menu"});` | Seen: the touch key is too narrow for "Patterns"; the last letter is cut off. "Pattern" may fit. |

## PiDigitsLab

| Line | Now | Why |
|---:|---|---|
| 1133 | `TEXTOUT_P("digit exactly equally often, yet fails pairs.",4,180,1,RGB(60,60,60));` | C1 on the calculator: Compare All Six uses the digits in use (100 to 5,000, line 1094). With 100 to 229 the table above this sentence shows the poor generator passing the pairs test (p = 1.000 at 100, 0.453 at 200). True from 230 digits on. The sentence starts on line 1132. |
| 1280 | `"A test can find evidence against a pattern;",` | Not mended on the page, which says it right (line 208: 'evidence against randomness'). Here it is the wrong way round: these tests find evidence of a pattern, that is, against randomness; what they cannot do is prove there is none (line 1281). Suggested: "A test can find evidence of a pattern;". |
| 1317 | `"(chi-square 0), but its pairs fail badly."},` | The same claim on the About page 'Reading the Results' (lines 1315-1317), with no number of digits. True at 1,000 digits, where the program starts; false at 100 to 229. |

## PrimeRaceLab

| Line | Now | Why |
|---:|---|---|
| 532 | `TEXTOUT_P("3s ahead by "+PRFmt(topV),8,47,1,RGB(90,90,90));` | Seen: with Zoom (x from 26,800 to 26,950) the red line runs through the "3" of this label. |
| 788 | `TEXTOUT_P(PRFmt(totP)+" pairs of neighbors up to "+PRFmt(PR_N)+": a prime and the next one.",4,20,1,RGB(0,0,0));` | C1: the program leaves out 2 and 5 and counts 3 and 7 as neighbors, and neither the screen nor its Help says so. |
| 892 | `"Count the primes and the squares of",` | W1: with whole squares the 1s are ahead at 99.5% of N; the classes even out only when each square counts as half a prime. It should say, in lines of about 40 characters, "Count each square of a prime as half a prime, add the squares to the primes, and the classes come out about even." |

## PrimeSpiralLab

| Line | Now | Why |
|---:|---|---|
| 73 | `EXPORT PS_HLC:=6.64;` | C1. The program itself works out 6.6458 for Euler's formula and shows 6.65; the value it starts with says 6.64. |
| 737 | `// chance that a random number that size is prime, from the prime number` | A comment only. The page says 'the probability that a random number of that size is prime'. |
| 785 | `hlC:=PSHLConst(aa,bb,cc);` | N1. A formula of your own that factors still gets a constant: for n^2 every factor of the product is 1, so line 802 prints a prediction with C = 1.00. It should be 0 when b^2 - 4ac is a perfect square, with a line that the formula factors. (Read, not run.) |
| 826 | `PSBar({"Formula","Values","List","","Help","Menu"});` | Seen: the touch key is too narrow for "Formula"; the last letter is cut off. |
| 1063 | `hi:=MAX(hi,PS_Chi);` | L5. Only the right end takes in the real value. When the real spiral is below every random one, xr in line 1083 falls left of the box or off the screen, and there is no red line. Add lo:=MIN(lo,PS_Chi); before line 1064. |

## PvsNPLab

| Line | Now | Why |
|---:|---|---|
| 390 | `line1:="You chose items "+PNNames(pickL)+".";` | W2: with one item it says "You chose items 3." |
| 392 | `line2:="They add to "+PNFmt(sumV)+": that IS an answer.";` | W2: "They add to 31" for a single item. |
| 395 | `line2:="They add to "+PNFmt(sumV)+", not "+PNFmt(tgt)+": not an answer.";` | W2: the same, for a wrong answer. |
| 398 | `line3:="Checking took "+PNFmt(SIZE(pickL))+" numbers to add and 1 comparison.";` | W2: "1 numbers to add" for a single item. The page has this right. |
| 428 | `line2:="First answer: group "+PNFmt(res(3))+", items "+PNNames(grpL)+".";` | W2: "items 3." when the answer is one item (target 31 in the example). |
| 483 | `IF grpNo==lastG THEN msgTxt:="Tried all "+PNFmt(lastG+1)+" groups.  No answer."; END;` | W1: after Go on past the 12 answers of the example, the last group still says "No answer." |

## RiemannLab

| Line | Now | Why |
|---:|---|---|
| 443 | `nPts:=155;` | The second new fault: 155 points for a stretch up to 200 wide. From 800 to 1,000 the drawn line crosses 0 only 96 times for 158 zeros, and line 498 says 'crosses 0 at each zero' (calc_chart.js). |
| 469 | `TEXTOUT_P("s = 1/2 + i t,  t from "+RLFmtD(tA,1)+" to "+RLFmtD(tB,1),4,20,1,RGB(0,0,0));` | W2: ends rounded to one decimal. t from 14.14 to 15.2 (allowed) shows 't from 14.1 to 15.2, Zeros here: 0', though 14.1347 lies in the stretch shown. |
| 539 | `RLListZeros(zeroL,"Zeros from t = 10 to "+RLFmt(tB),1);` | W2: the end of the stretch rounded to a whole number. |
| 541 | `RLListZeros(zeroL,"Zeros from t = "+RLFmt(tA)+" to "+RLFmt(tB),0);` | W2: both ends rounded to whole numbers: 14.14 to 15.2 becomes 'Zeros from t = 14 to 15' over 'No zeros in this range.' |
| 558 | `TEXTOUT_P("Found: "+RLFmt(SIZE(zeroL))+" zeros up to t = "+RLFmt(tTop),4,20,1,RGB(0,0,0));` | W2: the same rounding of T. |
| 682 | `TEXTOUT_P("Zeros found, t from 10 to "+RLFmt(tTop)+": "+RLFmt(nZ),6,24,2,RGB(0,0,0));` | W2: T = 21.1 (allowed) shows 't from 10 to 21: 2', but the second zero is at 21.022. |
| 701 | `IF act==1 THEN RLListZeros(zeroL,"Zeros up to "+RLFmt(tTop),1); END;` | W2: the same rounding of T. |
| 748 | `TEXTOUT_P("li(x) is too high in every row; R(x) is much closer.",4,192,1,RGB(60,60,60));` | W1: 'much closer' is too strong for the row 10^10 (R misses by 1,827.7, li by 3,103.6). 'R(x) is closer.' is true in every row. |
| 942 | `"watch the orange curve climb the steps.",` | N1: the calculator also keeps only the main part of each wave (line 318), and at most 50 zeros: 24.82 at x = 100, not 25. Better: 'climb toward the steps.' |

## TwinPrimeLab

| Line | Now | Why |
|---:|---|---|
| 623 | `TEXTOUT_P(TPFmt(TP_Gaps(1))+" twin pairs.  Most common gap: "+TPFmt(2*modeK)+" ("+TPFmt(bigC)+")",8,47,1,RGB(90,90,90));` | When two sizes of gap tie for the most common, only one is named (N = 150: gaps 2 and 4 both occur 11 times). |
| 683 | `TEXTOUT_P(TPFmt(gridS)+" to "+TPFmt(gridS+99)+":  "+TPFmt(nPr)+" primes,  "+TPFmt(nTw)+" twin pairs",4,20,1,RGB(0,0,0));` | One pair is written '1 twin pairs'. |
| 768 | `"Zhang (2013) proved some gap below",` | Zhang proved it in 2013 and it was printed in 2014; the page and the notes give 2014. |
