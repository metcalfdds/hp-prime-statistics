"""Round 105: puts the mended faults, their causes and the open choices into verify/standard/results.json (run once)."""
import json,os
f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','standard','results.json'); D=json.load(open(f)); D=[d for d in D if not d['name'].endswith('_output')]; N={d['name']:d for d in D}
F='''AnovaLab|Leaving a form of the Variances pages halfway put the label of the new numbers over the old result|The label was stored before the last form was answered
AnovaLab|A one-sided test said "No evidence they differ" when they differed in the other direction|One sentence was written for all three alternatives
BayesTree|Counts with no false positives gave a tree that did not match the counts, and nothing said so|Sensitivity and specificity stop at 0.999 on purpose; only the message was missing
BenfordLab|Small sets that follow Benford's law were called "nonconformity"|Limits meant for large sets were used at any size
BurrLab|How rare is this? used the shape left from another page under the data's name: 1 in 10,000 where the fit gives 1 in 35|Two pages shared one set of shape numbers
BurrLab|The hazard page said that the risk falls where its curve only rises|The Weibull limit is a special case that the sentence did not know
CentralLimit|The square-root law drew a curve when there was no population|One of two plots had no test for an empty population
DataLoad|A list's description was cut, so "= 100" could read "= 10"|Text was cut after 14 characters, whatever stood there
DataLoad|A list of one value showed an SD of 0|The SD of one value does not exist; 0 was used as a stand-in
DiceLab|Help said that rolling enough to be sure pays, and that the false accusations stay at alpha for any number of rolls|The sentences were written from the idea of the game, not worked out from its points
DNAMixLR|The same allele could be entered twice and was taken as two alleles (LR 45.080)|The form asked for different alleles but did not test for them
DNAMixLR|The fallacy page printed a probability above 1 when the LR was below 1|The formula was written for an LR above 1
EpiStats|"Significant" stood on the tests page for every table|It was the key to the stars, printed whether or not a star was shown
EpiStats|PPV or NPV of 0/0 read 0.0%, and an odds ratio of exactly 999 read "undefined"|999 was both a number and the code for undefined, and two places had no test for 0/0
EpiStats|The sample size for a power near 0 was wrong|Under half of alpha the formula squares a negative number; the form took any power
FDAES|A Liversidge age that its own page rejects could still be pooled, and gave "probably < 18, P < 0.1%"|The page tested the estimate against the lower limit from the mature teeth; the pool's menu did not
FDAES|The same teeth could be counted twice in the pool with no warning|Only a help page said not to do it
FinanceLab|TOTAL and NPV did not agree for a flow with more than two decimals|One rounded to the cent and the other did not
FinanceLab|IRR% gave rates when every flow was 0|Every rate balances zero flows, and the search took the first it met
FinanceLab|Amortization worked with an old payment while the payment was still "?"|It read the register's last value without asking whether it was known
FitCheck|A sentence could say "Median = 10.5 < mean = 8.90"|The sentence went by the skewness and did not compare the two numbers
Norm3|x was shown with two decimals beside the probability of the unrounded x: 3.12 beside 0.7734, which belongs to 3.115|The number of decimals did not depend on the size of the SD
RankLab|Spearman with ties colored both tails for a p-value that uses one|The picture took the null distribution to be symmetric
RegressLab|Help said that a power that adds nothing means that the degree before it is enough|True for most curves, false for an S-shaped one
RegressLab|A fit that misses a little printed R² 1.0000|Rounded up
ResampLab|After 10 shuffles the page could say "less than once in 10,000"|A count of 0 was read as a very small probability
ScatterLab|An arrow key also moved the point along the other axis|Both coordinates were rounded at each step
ScatterLab|"Low leverage: little pull" stood where one point swings the slope|The page calls leverage high above 4/n, a limit that a set of 4 points or fewer can never pass
StatDist|Right entries were refused, such as a Normal with mean 10,000 and SD 1 at x = 10,000|The program tested two bounds of its own that the student had not typed
StudRange|A typed 100 was drawn and labeled as 60|The plot's limit was applied without a word
TankLab|Help said that the rule spreads the least; the largest number seen spreads less|"Least among unbiased rules" was shortened
TestChooser|One column of the table read "Cox regress." for four other tests|The table's list had no words for those four, and its last entry was used for anything not listed
TTestLab|With long decimals step 4 showed another t than step 5|Step 4 was written from rounded numbers
TTestLabG|With long decimals step 4 showed another t than step 5|Step 4 was written from rounded numbers
Blackjack|Hint said to stand on two aces, whatever the dealer shows; to hit is right|The table of soft hands starts at 13. Two aces count 12, so the program asked for item 0 of a list, which the calculator reads as the last item
Keno|"Half the players did worse" could stand beside the worst result possible|The median was described without looking for ties
Roulette|"More spins: fewer players ahead" is false for bets on one number|True for even-money bets, written for all'''
for l in F.split('\n'):
    n,w,c=l.split('|'); N[n]['fixed'].append({'date':'2026-12-22','what':w,'cause':c})
N['TwinPrimeLab_Claude']['fixed'].append({'date':'2026-12-22','what':'Number Grid expected 8.5 twin pairs from 1 to 100; the integral gives 13.5','cause':'The density at the middle of the block was used for the whole block, and near 1 it changes too fast for that'})
N['PrimeSpiralLab_Claude']['fixed'].append({'date':'2026-12-22','what':'A 7 by 7 spiral with no prime in it stopped the program','cause':'Division by a count of 0 (found in the new version before it was finished)'})
C='''BayesTree|Sensitivity and specificity stop at 0.999, also for typed counts|so that nothing is divided by 0
BenfordLab|Nigrini's words need 1,000 values (3,000 for two digits)|our own limits, from made-up sets that follow the law
CentralLimit|The usual run is 200 samples, about 73 seconds by count|the first means landing one by one is what teaches
DiceLab|A roll costs 1 point, so at 1 in 4 or 1 in 5 it is best not to roll|so that evidence has a price
DNAMixLR|"Excluded" stands for every LR of 0, also when only the number of contributors fails|left for Roger in an earlier review
FDAES|The SD of one method alone is multiplied by 1.25|FDAES's own cautious allowance, said on the screen
FDAES|"Bayesian posterior" with no word about a prior|open decision D6
Norm3|The title shows the mean and SD with three decimals, so a tiny SD reads 0.000|open decision D14
StatDist|The typed ends of Between stop at -10,000 and 10,000|"cap everything at reasonable values", 5 November 2026
StudRange|Harter's year is 1959 on one page and 1960 on another|decision D13, left as it was
TestChooser|Quiz case 7 accepts only the t-test, though values with many zeros could take the rank test|question D4
RankLab|The "3 criteria" preset calls 43 judges independent though the same lawyers rated them|the honest design beside the halo preset
ScatterLab|Esc while adding points ends the program and drops them|said on the screen
Blackjack|200 players of 50 hands take about 16 seconds by count|a full picture; Esc stops it'''
for l in C.split('\n'):
    n,w,r=l.split('|'); N[n]['choices'].append({'what':w,'reason':r,'state':'waiting for Roger'})
json.dump(D,open(f,'w'),indent=1,ensure_ascii=False); print(len(D),sum(len(d['fixed']) for d in D),len([d for d in D if d['fixed']]))
