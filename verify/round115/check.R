# check.R -- round 115: a few numbers of the four programs, worked out by R's own functions
z <- function(n, a, b, tol) cat(sprintf("%-58s program %-12s R %-14s %s\n", n, format(a, digits=8), format(b, digits=8), if (abs(a-b) <= tol) "agrees" else "DIFFERS"))
# CheckLab: p-values and table values
z("CheckLab: t(28) = 2.20", .0362, 2*pt(-2.2, 28), 5e-5); z("CheckLab: F(2, 57) = 3.10", .0527, pf(3.1, 2, 57, lower.tail=FALSE), 5e-5); z("CheckLab: chi-square(1) = 3.70", .0544, pchisq(3.7, 1, lower.tail=FALSE), 5e-5)
z("CheckLab: t table, 100 df, 0.1", 1.29007, qt(.9, 100), 5e-6); z("CheckLab: the tail that 3.690 cuts off, 27 df", .0004995, pt(-3.69, 27), 5e-8); z("CheckLab: F table, 20 and 20 df, 0.05", 2.124, qf(.95, 20, 20), 5e-4); z("CheckLab: chi-square table, 20 df", 31.410, qchisq(.95, 20), 5e-4)
# MetaLab: the 13 BCG trials, RR; the 8 CBT trials, OR; Egger's line; a 2 x 2 table with two zeros
a <- c(4,6,3,62,33,180,8,505,29,17,186,5,27); n <- c(123,306,231,13598,5069,1541,2545,88391,7499,1716,50634,2498,16913); b <- c(11,29,11,248,47,372,10,499,45,65,141,3,29); m <- c(139,303,220,12867,5808,1451,629,88391,7277,1665,27338,2341,17854)
y <- log(a/n/(b/m)); v <- 1/a-1/n+1/b-1/m; w <- 1/v; f <- weighted.mean(y,w); Q <- sum(w*(y-f)^2); t2 <- (Q-12)/(sum(w)-sum(w^2)/sum(w)); u <- 1/(v+t2); g <- weighted.mean(y,u); s <- 1/sqrt(sum(u))
z("MetaLab: BCG, fixed RR", .650, exp(f), 5e-4); z("MetaLab: BCG, Q", 152.23, Q, 5e-3); z("MetaLab: BCG, tau-squared", .309, t2, 5e-4); z("MetaLab: BCG, random RR", .490, exp(g), 5e-4); z("MetaLab: BCG, random, upper end", .695, exp(g+qnorm(.975)*s), 5e-4)
rd <- a/n-b/m; vd <- a*(n-a)/n^3+b*(m-b)/m^3; e <- summary(lm(I(rd/sqrt(vd)) ~ I(1/sqrt(vd))))$coefficients[1,]; z("MetaLab: BCG, RD, Egger's t", -3.50, e[[3]], 5e-3); z("MetaLab: BCG, RD, Egger's p", .0049, e[[4]], 5e-5)
A <- c(10,3,5,7,5,18,2,2); N <- c(29,20,33,20,13,110,25,22); B <- c(23,15,14,6,9,20,6,4); M <- c(52,37,32,20,15,91,24,25); i <- 6:8; y <- log(A*(M-B)/B/(N-A)); v <- 1/A+1/(N-A)+1/B+1/(M-B); w <- 1/v[i]; f <- weighted.mean(y[i],w); h <- qt(.975,1)/sqrt(sum(w))
z("MetaLab: CBT trials 6 to 8, prediction interval, low", .011, exp(f-h), 5e-4); z("MetaLab: CBT trials 6 to 8, prediction interval, high", 32.0, exp(f+h), .05); z("MetaLab: RD of 0 of 10 and 0 of 100", .041, .5/11-.5/101, 5e-4)
# OCLab: the opening chart, the t-test, a plan, Find n
z("OCLab: two-sided z, n = 9, mean 110, not rejected", .4840, diff(pnorm(c(-1,1)*qnorm(.975)-2)), 5e-5); z("OCLab: upper-tail t, n = 4, mean 112.5, not rejected", .6358, pt(qt(.95,3), 3, 12.5*2/15), 5e-5); z("OCLab: plan n = 50, c = 2, p = 0.05", .5405, pbinom(2,50,.05), 5e-5); z("OCLab: lot of 10, n = 5, one defective", .5, phyper(0,1,9,5), 1e-9)
z("OCLab: t-test, n = 4, mean 130, upper tail", .9084, 1-pt(qt(.95,3), 3, 4), 5e-5); z("OCLab: plan n = 110, c = 3 at p = 0.06", .0980, pbinom(3,110,.06), 5e-5)
# CICatcher: the coverages of help 2 to 4 and the tolerance factor
k <- 0:20; d <- dbinom(k,20,.1); ph <- k/20; c1 <- qnorm(.975); W <- abs(ph-.1) <= c1*sqrt(ph*(1-ph)/20); S <- abs(ph-.1) <= c1*sqrt(.09/20); X <- sapply(k, function(j) { q <- binom.test(j,20)$conf.int; q[1] <= .1 & .1 <= q[2] })
z("CICatcher: Wald catches", 87.6, 100*sum(d[W]), .05); z("CICatcher: Wilson catches", 95.7, 100*sum(d[S]), .05); z("CICatcher: Exact catches", 98.9, 100*sum(d[X]), .05); z("CICatcher: z with s, n = 10", 91.8, 100*(1-2*pt(-c1,9)), .05)
r <- function(x) uniroot(function(q) pnorm(x+q)-pnorm(x-q)-.9, c(0,x+9), tol=1e-12)$root; G <- function(k) integrate(Vectorize(function(x) 2*dnorm(x)*pchisq(9*(r(x/sqrt(10))/k)^2, 9, lower.tail=FALSE)), 0, 7, rel.tol=1e-9)$value; z("CICatcher: k, n = 10, 95 % and 90 %", 2.856, uniroot(function(k) G(k)-.95, c(2,4), tol=1e-9)$root, 5e-4)
