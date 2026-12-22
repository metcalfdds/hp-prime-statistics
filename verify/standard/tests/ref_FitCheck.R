# ref_FitCheck.R -- the reference numbers of test_FitCheck.py, from R:   Rscript ref_FitCheck.R > ref_FitCheck.txt
# Each line: kind | the entry | the numbers.  NULL stands where R has no answer.
options(digits = 12, warn = -1); set.seed(7)
j <- function(x) paste(sprintf("%.12g", x), collapse = ",")
L <- list(c(1,2,3), c(1,2,4), c(1,1,2), c(1,1,1,2), c(1,2,3,4), c(3,9,4,8,1), c(1,1,1,1,2), c(0,0,0,0,1e6), c(1e6,1e6+1,1e6+5,1e6+3), c(.0001,.0002,.0004,.0003,.0007,.0002), c(1e-9,2e-9,5e-9), c(1000.001,1000.002,1000.005,1000.003),
  c(-5,-2,0,1,8), c(1e49,2e49,5e49), c(2,4,4,4,10,11,11,11,12,20), c(1,1,2,2,2,3,3,4,9,15), c(1,2,3,4,5,6,7,1e6), 1:11, 1:12, 1:30, 1:31, round(rnorm(40, 100, 15), 1), round(rexp(60), 2), round(rnorm(150), 3), round(runif(100), 3), c(rep(1, 20), 2), c(0,1,0,1,1,0,1,0,1,1), round(rnorm(400, 50, 8), 1))
for (x in L) { n <- length(x); s <- max(abs(x - mean(x))); z <- sort((x - mean(x)) / sd(x)); w <- shapiro.test(if (n < 5001) x / max(abs(x)) else x)
  i <- 1:n; A <- -n - mean((2 * i - 1) * (pnorm(z, log.p = TRUE) + pnorm(rev(z), lower.tail = FALSE, log.p = TRUE))); D <- max(i / n - pnorm(z), pnorm(z) - (i - 1) / n); m <- function(k) mean(((x - mean(x)) / s)^k)
  AA <- A * (1 + .75 / n + 2.25 / n^2); pA <- if (AA < .2) 1 - exp(-13.436 + 101.14 * AA - 223.73 * AA^2) else if (AA < .34) 1 - exp(-8.318 + 42.796 * AA - 59.938 * AA^2) else if (AA < .6) exp(.9177 - 4.279 * AA - 1.38 * AA^2) else exp(1.2937 - 5.709 * AA + .0186 * AA^2)
  cat("norm|", j(x), "|", j(c(mean(x), sd(x), w$statistic, w$p.value, A, AA, pA, D, m(3) / m(2)^1.5, m(4) / m(2)^2 - 3, median(x))), "\n", sep = "") }
for (x in L) { x <- sort(x); n <- length(x); if (n > 30) next; g <- if (n < 8) c(1,1) else if (n < 11) c(1,2) else if (n < 14) c(2,2) else c(2,3)
  f <- function(x) if (x[n] == x[n-g[1]]) 0 else (x[n] - x[n-g[1]]) / (x[n] - x[g[2]]); r <- max(f(x), f(-rev(x))); h <- 0; for (k in 1:10) { M <- matrix(rnorm(n * 40000), n); M <- matrix(M[order(col(M), M)], n); h <- h + sum((M[n,] - M[n-g[1],]) / (M[n,] - M[g[2],]) > r) }
  cat("dixon|", j(x), "|", j(c(r, h / 4e5)), "\n", sep = "") }   # one end, 400,000 simulated normal samples
G <- list(c(10,20), c(0,0,5), c(1,0), c(5,5,5), c(1000000,1000001,999999), c(123456789,5,7), rep(1,120), c(12345,2,3,4), c(7,9,12,8,3), c(50,0,50,0), c(3,3,3,1000), c(1,1), c(60,40), c(59,41), c(210,250,240,300))
for (x in G) { t <- chisq.test(x); cat("gof|", j(x), "|", j(c(t$statistic, t$parameter, t$p.value, pchisq(t$statistic, t$parameter, lower.tail = FALSE, log.p = TRUE))), "\n", sep = "") }
P <- list(list(c(10,20,30), c(.2,.3,.5)), list(c(5,5), c(.001,.999)), list(c(0,100), c(.001,.999)), list(c(3,4,5), c(1,1,2)), list(c(98,2), c(.99,.01)), list(c(20,30,50), c(20,30,50)))
for (e in P) { t <- chisq.test(e[[1]], p = e[[2]], rescale.p = TRUE); cat("prop|", j(e[[1]]), ";", j(e[[2]]), "|", j(c(t$statistic, t$parameter, t$p.value)), "\n", sep = "") }
S <- list(c(100,0,0,0,0,0,0,0,0,0,1), c(1000000,1), c(268,79,17,1), c(144,91,32,11,2), c(0,5,5,5), c(0,0,0,7), c(10,10), c(1,1,1,1,1,1,1,1), c(100000,1))
for (f in S) { k <- length(f); l <- sum((0:(k-1)) * f) / sum(f); p <- c(dpois(0:(k-2), l), ppois(k-2, l, lower.tail = FALSE)); E <- sum(f) * p; X <- sum((f - E)^2 / E); cat("pois|", j(f), "|", j(c(l, X, k - 2, if (k > 2) pchisq(X, k - 2, lower.tail = FALSE) else -1, E)), "\n", sep = "") }
B <- list(c(6,27,42,20,5), c(1,0), c(0,1), c(3,4,3), c(99,1), c(1000,1,0), c(5,5,5,5), c(0,0,0,0,9,1), c(0,50,0))
for (f in B) for (p0 in c(-1, .5, .001, .999, .3)) { n <- length(f) - 1; q <- if (p0 < 0) sum((0:n) * f) / n / sum(f) else p0; if (q > 0 && q < 1) { E <- sum(f) * dbinom(0:n, n, q); X <- sum((f - E)^2 / E); d <- n - (p0 < 0); cat("bin|", j(f), ";", p0, "|", j(c(q, X, d, if (d > 0) pchisq(X, d, lower.tail = FALSE) else -1, E)), "\n", sep = "") } }
for (e in list(c(0,1,.5), c(1,1,.5), c(0,10,.5), c(10,10,.5), c(5,10,.5), c(4,10,.5), c(61,100,.5), c(60,100,.5), c(59,100,.5), c(339,870,.791), c(0,10,.001), c(1,10,.00001), c(1,10,.99999), c(10,10,.999), c(9,10,.999), c(0,10000,.0001), c(1,10000,.0001), c(5000,10000,.5), c(5100,10000,.5), c(0,10000,.5), c(10000,10000,.5), c(3,100,.1), c(20,100,.1), c(50,100,.4), c(1,3,.3333), c(99,100,.95), c(100,100,.95)))
  cat("exact|", j(e), "|", j(c(binom.test(e[1], e[2], e[3])$p.value, pbinom(e[1], e[2], e[3]), pbinom(e[1] - 1, e[2], e[3], lower.tail = FALSE), dbinom(e[1], e[2], e[3]))), "\n", sep = "")
