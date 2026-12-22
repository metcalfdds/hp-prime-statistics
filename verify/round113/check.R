# check.R -- round 113: a few numbers of the four programs, worked out by R's own functions
z <- function(n, a, b, tol) cat(sprintf("%-58s program %-12s R %-14s %s\n", n, format(a, digits=8), format(b, digits=8), if (abs(a-b) <= tol) "agrees" else "DIFFERS"))
# LRLab: the cashier (Lucy 12.5), the clavicle's odds against 1 to 100
lr <- dnorm(185.5, 181.6, 5.41) / dnorm(185.5, 177.5, 9.76); z("LRLab: LR of the cashier's height", 1.947, lr, 5e-4)
z("LRLab: P(Hp | E) from odds of 1 to 100", .0191, lr/100/(1+lr/100), 5e-5); z("LRLab: P(Hp | E) from odds of 231 to 113", .7992, lr*231/113/(1+lr*231/113), 5e-5)
# TrendTest: snoring and heart disease; R prints Armitage's N form, the program Mantel's (N-1)
x <- c(24,35,21,30); n <- c(1379,638,213,254); t <- prop.trend.test(x, n, c(0,2,4,5)); N <- sum(n)
z("TrendTest: chi-square for trend, snoring", 72.659, unname(t$statistic)*(N-1)/N, 5e-4)
z("TrendTest: odds ratio, level 4 to level 1", 7.561, (30/224)/(24/1355), 5e-4)
# GaltonBoard: a bin, its normal area, the Poisson page
z("GaltonBoard: P(4), 8 rows", .2734, dbinom(4,8,.5), 5e-5); z("GaltonBoard: normal area 3.5 to 4.5", .2763, diff(pnorm(c(3.5,4.5),4,sqrt(2))), 5e-5)
z("GaltonBoard: 128 rows against the Poisson", .0031, dbinom(4,128,4/128)-dpois(4,4), 5e-5)
# DescribeLab: the men's ages, from the program's own list
s <- paste(readLines(file.path(Sys.getenv("REPO", "."), "programs/DescribeLab_beta_ver03.txt"), encoding="UTF-8"), collapse=" "); a <- as.numeric(strsplit(sub("\\}.*", "", sub("^.*dscRA := \\{", "", s)), ",")[[1]])
h <- hist(a, breaks=seq(14.5,44.5,3), plot=FALSE); m <- rep(h$mids, h$counts); cs <- c(0,cumsum(h$counts)); q <- function(p) approx(cs, h$breaks, p*length(a))$y
for (i in list(c("mean of the table",24.58,mean(m)), c("mean",24.60,mean(a)), c("median of the table",22.84,q(.5)), c("Q1 of the table",20.03,q(.25)), c("Q3 of the table",26.83,q(.75)))) z(paste("DescribeLab: ages,", i[1]), as.numeric(i[2]), as.numeric(i[3]), 5.1e-3)
z("DescribeLab: ages, s of the table", 6.226, sd(m), 5e-4); z("DescribeLab: ages, s", 6.113, sd(a), 5e-4)
