# check.R: a few numbers of CipherLab 1 to 5 worked out with R's own functions. From the top of the repository: Rscript verify/round122/check.R
z <- function(n, a, b, tol) cat(sprintf("%-66s program %-10s R %-12s %s\n", n, format(a, digits=8), format(b, digits=8), if (abs(a-b) <= tol) "agrees" else "DIFFERS"))
# CipherLab1: the two sentences, shift 3
E <- c(8167,1492,2782,4253,12702,2228,2015,6094,6966,153,772,4025,2406,6749,7507,1929,95,5987,6327,9056,2758,978,2360,150,1974,74); p <- E/sum(E)
m <- "THE JURY HEARD THAT THE BITE MARK COULD NOT BE TIED TO ONE PERSON. A MATCH THAT SOUNDS CERTAIN IS NOT THE SAME AS A MATCH THAT HAS BEEN MEASURED."
l <- utf8ToInt(gsub("[^A-Z]", "", m))-64; n <- tabulate(l, 26)
z("CipherLab1: chi-square at the right shift", 30.9, suppressWarnings(chisq.test(n, p=p)$statistic), .05); k <- function(s) sum((n[((0:25+s) %% 26)+1]-sum(n)*p)^2/(sum(n)*p)); z("CipherLab1: next lowest chi-square", 342.5, sort(sapply(0:25, k))[2], .05)
z("CipherLab1: index of coincidence, keyword A, length 1", .078, sum(choose(n, 2))/choose(sum(n), 2), .0005); z("CipherLab1: English matches itself", .0655, sum(p^2), .0001)
z("CipherLab1: decibans an E is worth", 5.19, 10*log10(26*p[5]), .01); z("CipherLab1: decibans a letter on average, right shift", 1.6, 10*sum(p*log10(26*p)), .05)
# CipherLab2: the 5% line for 25 degrees of freedom
z("CipherLab2: the 5% line, 25 degrees of freedom", 37.65, qchisq(.95, 25), .005)
# CipherLab3: the most odd numbers that have to be tried for n = 3233
z("CipherLab3: the most tries for n = 3,233", 27, floor((floor(sqrt(3233))-1)/2), 0)
# CipherLab4: coins and birthdays
z("CipherLab4: 112 to 144 heads of 256 coins, %", 96.1, 100*sum(dbinom(112:144, 256, .5)), .05); z("CipherLab4: 23 people share a birthday, %", 50.7, 100*pbirthday(23), .05); z("CipherLab4: 80 people, over 99.9 %", 99.991, 100*pbirthday(80), .001)
set.seed(1); e <- 1000*diff(pbinom(c(-1,113,117,121,125,130,134,138,142,256), 256, .5)); one <- replicate(20000, { x <- rbinom(1000, 256, .5); o <- table(cut(x, c(-1,113,117,121,125,130,134,138,142,256))); 2*pnorm(-abs(mean(x)-128)/(8/sqrt(1000))) < .05 || pchisq(sum((o-e)^2/e), 8, lower.tail=FALSE) < .05 }); z("CipherLab4: one of two P under 0.05: 1 run in", 11, 1/mean(one), .6)
# CipherLab5: version 8-L, two blocks of 97 + 24 words, 12 wrong words put right in each
rd <- function(p) pbinom(12, 121, 1-(1-p)^8)^2; z("CipherLab5: half the codes read at, % of the squares", 1.17, 100*uniroot(function(p) rd(p)-.5, c(.001, .1), tol=1e-10)$root, .005)
z("CipherLab5: P of chi-square 1.12 over 2 amounts", .571, pchisq(1.12, 2, lower.tail=FALSE), .001); w <- prop.test(77, 100, correct=FALSE)$conf.int; z("CipherLab5: 77 of 100 read, lower end of the interval, %", 67.846, 100*w[1], .01); z("CipherLab5: 77 of 100 read, upper end, %", 84.157, 100*w[2], .01)
