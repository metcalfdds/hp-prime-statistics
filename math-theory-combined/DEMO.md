# Three versions of six HP Prime labs

*Statisticles* · Volume IV · Roger Metcalf · Review build 1

What changes when two programmers start with the same question? Roger gave ChatGPT the [PPL lessons Claude had collected](https://github.com/metcalfdds/hp-prime-statistics/blob/3adfda74b7d74395db2e0faf0baf9b4a937358e0/docs/ppl-rules-for-any-assistant.md). Claude wrote a parallel set. Roger then asked ChatGPT to put the best parts of each pair into one program. Each exercise starts with the mathematics, compares the two designs, and follows one line of PPL into the combined version.

These are **desktop reconstructions** from the programs’ drawing commands at 320 × 240. The fonts are approximate. Each column links to its source. The first column uses ChatGPT revision 2, and the second preserves Claude’s earlier screens for discussion, including a claim corrected in the Riemann exercise. The [replay script](tests/render_demo.py) supplies the missing desktop REVERSE command for Claude’s perfect-number example. The six combined programs run independently of that script.

For the next review, use the [HP Prime Virtual Calculator checklist](VIRTUAL_PRIME.md).

## 1. Collatz · One more changes everything

Start at 27. Halve an even number or triple an odd number and add one. How much difference could it make to start at 28 instead?

| [ChatGPT](https://github.com/metcalfdds/hp-prime-statistics/blob/00ae650a5c4ffa2033f065cc320df06f341b493e/extras/number-theory-chatgpt/CollatzLab_ChatGPT.txt) | [Claude](https://github.com/metcalfdds/hp-prime-statistics/blob/3adfda74b7d74395db2e0faf0baf9b4a937358e0/math-theory-claude/CollatzLab_Claude.txt) | [Combined](programs/CollatzLab_Combined.txt) |
| --- | --- | --- |
| ![Collatz, ChatGPT. Count the steps](screens/Collatz_ChatGPT.png) | ![Collatz, Claude. Try the next number](screens/Collatz_Claude.png) | ![Collatz, Combined. Turn the paths into data](screens/Collatz_Combined.png) |

### ChatGPT · Count the steps

With 27 as the starting value, the path takes **111 steps** to reach 1. It climbs to **9,232** at step 77. The plot gives us two measurements to keep for every starting number, the length of the trip and the highest point.

### Claude · Try the next number

The red and blue segments show which rule the program applied. Tap **n+1**. Starting at 28 takes just **18 steps**, with a peak of 52. Switch to the logarithmic scale to see the small values that the big peak hid.

### Combined · Turn the paths into data

Choose **New range**, enter 1 and 300, then select **Burr XII fit and survival** and **Raw peak value**. Advance to the graph. The teal points show how often paths reach at least a given height. The orange curve is the fitted model.

**Find this line in the combined program**

```text
runV:=jcl_ntclCL2Run(startN,1);
```

The last argument tells the routine to keep the path. The batch uses 0 to keep only summaries. Why treat the fit as descriptive? Different paths can meet and then share every remaining step.

## 2. Riemann · How close is close enough?

The first well-known crossing on the critical line is near a height of 14.134725. What should the calculator show when the input itself is rounded?

| [ChatGPT](https://github.com/metcalfdds/hp-prime-statistics/blob/00ae650a5c4ffa2033f065cc320df06f341b493e/extras/number-theory-chatgpt/RiemannLab_ChatGPT.txt) | [Claude](https://github.com/metcalfdds/hp-prime-statistics/blob/3adfda74b7d74395db2e0faf0baf9b4a937358e0/math-theory-claude/RiemannLab_Claude.txt) | [Combined](programs/RiemannLab_Combined.txt) |
| --- | --- | --- |
| ![Riemann, ChatGPT. Measure the distance from zero](screens/Riemann_ChatGPT.png) | ![Riemann, Claude. Look for crossings](screens/Riemann_Claude.png) | ![Riemann, Combined. Compare at the same point](screens/Riemann_Combined.png) |

### ChatGPT · Measure the distance from zero

Enter **0.5** and **14.134725**. The accelerated eta calculation gives a magnitude of about **0.000000112**. A small number is evidence worth investigating. It cannot certify an exact zero.

### Claude · Look for crossings

Between heights 10 and 50, the search finds **10 sign changes**. The smooth estimate is 9.42. **Spot the error in the original green line.** Agreement with an estimate cannot tell us whether the search missed a crossing.

### Combined · Compare at the same point

Choose **Evaluate zeta and compare**. The Riemann–Siegel approximation gives about **0.000002600** at the same input. The two methods approximate the same magnitude. The screen reports how far apart the estimates fall.

**Find this line in the combined program**

```text
absDiff:=ABS(ntrzv6z(3)-rsMag);
```

The code compares two estimates. Their difference is not an error bound. Try a check with a known answer by entering 2 and 0. The real part should be close to π²/6, or 1.644934.

## 3. Euclid · Nine divisions and a check by hand

Euclid’s algorithm finds the greatest common divisor of 89 and 55. Why keep all nine divisions when the answer is only 1?

| [ChatGPT](https://github.com/metcalfdds/hp-prime-statistics/blob/00ae650a5c4ffa2033f065cc320df06f341b493e/extras/number-theory-chatgpt/EuclidLab_ChatGPT.txt) | [Claude](https://github.com/metcalfdds/hp-prime-statistics/blob/3adfda74b7d74395db2e0faf0baf9b4a937358e0/math-theory-claude/EuclidLab_Claude.txt) | [Combined](programs/EuclidLab_Combined.txt) |
| --- | --- | --- |
| ![Euclid, ChatGPT. Save the arithmetic](screens/Euclid_ChatGPT.png) | ![Euclid, Claude. Follow the remainders](screens/Euclid_Claude.png) | ![Euclid, Combined. Reuse the same pair](screens/Euclid_Combined.png) |

### ChatGPT · Save the arithmetic

The table records the dividend, divisor, quotient, and remainder. The calculation also gives two coefficients, **−21 and 34**. Substitute them into **89 × (−21) + 55 × 34** and you get 1.

### Claude · Follow the remainders

The next division always uses the previous remainder. Look down the list. Each quotient is 1 until the very last division. Tap **Squares** to see what the divisions mean inside an 89 by 55 rectangle.

### Combined · Reuse the same pair

In **Step Through Euclid**, tap **Facts**. Here the coefficient −21 and the inverse 34 differ by 55. Check the inverse directly. Multiplying **89 × 34** gives 3,026, exactly one more than 55 × 55.

**Find this line in the combined program**

```text
jeu_EL_Bezout:={origA,origB,x0,y0,gVal};
```

The program stores the coefficients in the order you entered the numbers. Reverse 89 and 55. The greatest common divisor stays 1. Which coefficient now goes with 55?

## 4. Perfect numbers · How can 1 and 2 both be right?

Both programs say 28 is perfect. One displays a ratio of 1 and the other displays a ratio of 2. Before you change a line of code, check what each program added.

| [ChatGPT](https://github.com/metcalfdds/hp-prime-statistics/blob/00ae650a5c4ffa2033f065cc320df06f341b493e/extras/number-theory-chatgpt/PerfectLab_ChatGPT.txt) | [Claude](https://github.com/metcalfdds/hp-prime-statistics/blob/3adfda74b7d74395db2e0faf0baf9b4a937358e0/math-theory-claude/PerfectNumberLab_Claude.txt) | [Combined](programs/PerfectNumberLab_Combined.txt) |
| --- | --- | --- |
| ![Perfect numbers, ChatGPT. Leave out 28](screens/PerfectNumber_ChatGPT.png) | ![Perfect numbers, Claude. Include 28](screens/PerfectNumber_Claude.png) | ![Perfect numbers, Combined. Show both definitions](screens/PerfectNumber_Combined.png) |

### ChatGPT · Leave out 28

The proper divisors of 28 are 1, 2, 4, 7, and 14. Add them to get **s(28) = 28**. Divide their sum by 28 and you get **1**. That is the first ratio.

### Claude · Include 28

Claude lists the same five proper divisors. The ratio at the top uses all six divisors, including 28 itself. Their sum is **56**. Divide by 28 and you get **2**. The equal bars compare the proper sum with 28.

### Combined · Show both definitions

Choose **One Number**. The two ratios now appear together. Including the number adds one to the ratio. The program uses the **exact difference** between the proper sum and the number to decide whether it is perfect.

**Find this line in the combined program**

```text
jpn_PN_Gap:=sV-nVal;
```

Tap New and enter 2,097,152. Its proper divisors add to 2,097,151. Both ratios round to the same six decimals as they did for 28. The gap of −1 tells us the number is deficient.

## 5. Goldbach · Six ways to make 100

Write 100 as the sum of two primes. Does switching the order make another answer? Decide on a counting rule before you ask the Prime.

| [ChatGPT](https://github.com/metcalfdds/hp-prime-statistics/blob/00ae650a5c4ffa2033f065cc320df06f341b493e/extras/number-theory-chatgpt/GoldbachLab_ChatGPT.txt) | [Claude](https://github.com/metcalfdds/hp-prime-statistics/blob/3adfda74b7d74395db2e0faf0baf9b4a937358e0/math-theory-claude/GoldbachLab_Claude.txt) | [Combined](programs/GoldbachLab_Combined.txt) |
| --- | --- | --- |
| ![Goldbach, ChatGPT. List the pairs](screens/Goldbach_ChatGPT.png) | ![Goldbach, Claude. Draw each sum](screens/Goldbach_Claude.png) | ![Goldbach, Combined. Make each count a point](screens/Goldbach_Combined.png) |

### ChatGPT · List the pairs

Keep the smaller prime first. The list starts with **3 + 97** and ends with **47 + 53**. There are six unordered pairs. Reversing them would count the same six possibilities again.

### Claude · Draw each sum

Follow the red segment from 3 on the upper scale to 97 on the lower one. All six segments cross at **50** because each pair has the same average. Try another even number and predict where its lines will meet.

### Combined · Make each count a point

In **The Goldbach Comet**, enter **4 and 1,002**. Each dot represents one even number and its pair count. Red marks multiples of 3. The highest observed count in this window is **52 at 990**. The gray curve shows estimates.

**Find this line in the combined program**

```text
pMat(kk,2):=evenN-pList(kk);
```

The first column contains the smaller prime. Subtraction supplies its partner in column two. Try 10 before a large run. The rows should be (3, 7) and (5, 5). The equal pair counts once.

## 6. Twin primes · Where did one gap go?

Through 10,000 there are 1,229 primes. That makes 1,228 gaps between consecutive primes. Why does the histogram show only 1,227?

| [ChatGPT](https://github.com/metcalfdds/hp-prime-statistics/blob/00ae650a5c4ffa2033f065cc320df06f341b493e/extras/number-theory-chatgpt/TwinPrimeLab_ChatGPT.txt) | [Claude](https://github.com/metcalfdds/hp-prime-statistics/blob/3adfda74b7d74395db2e0faf0baf9b4a937358e0/math-theory-claude/TwinPrimeLab_Claude.txt) | [Combined](programs/TwinPrimeLab_Combined.txt) |
| --- | --- | --- |
| ![Twin primes, ChatGPT. Count the pairs](screens/TwinPrime_ChatGPT.png) | ![Twin primes, Claude. Compare with a prediction](screens/TwinPrime_Claude.png) | ![Twin primes, Combined. Check the denominator](screens/TwinPrime_Combined.png) |

### ChatGPT · Count the pairs

A twin pair consists of two primes that differ by 2. Up to **10,000**, the program counts **205 pairs**. The largest gap between consecutive primes is 36. It starts at 9,551.

### Claude · Compare with a prediction

The blue staircase counts the pairs as the upper limit grows. The red line predicts about **214.2** by 10,000. The observed count is about 96% of that prediction. The two lines need not coincide.

### Combined · Check the denominator

Choose **Gaps Between Odd Primes**. The red bar counts all 205 gaps of size 2. The first gap in the full list runs from **2 to 3**. Its length is 1, and it drops out when both endpoints must be odd.

**Find this line in the combined program**

```text
rawL(primeN):=gapV;
```

The code saves each gap before checking whether the previous prime is odd. Tap New and enter 13. The five gaps are 1, 2, 2, 4, and 2. Which four reach the histogram? Which three represent twins?

---

Sources and terms are listed in the [project notes](README.md).
