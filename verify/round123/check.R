# check.R (round 123): a few numbers of the changed programs, worked out with R's own functions.  REPO=. Rscript verify/round123/check.R
n <- 0; bad <- 0
ok <- function(what, good, d = "") { n <<- n + 1; if (!good) bad <<- bad + 1; cat(if (good) "agree   " else "DIFFER  ", what, " ", d, "\n", sep = "") }
# DiceLab: 10 rolls cost 1 point; a right call wins 50, a wrong one costs 50.  The gain over guessing at once, for a player who calls the
# die loaded when that is the likelier state (the loaded face unknown).  Every outcome of n rolls:
comp <- function(n) { g <- as.matrix(expand.grid(0:n, 0:n, 0:n)); g <- g[rowSums(g) <= n, , drop = FALSE]
  do.call(rbind, lapply(0:n, function(a) { h <- g[rowSums(g) <= n - a, , drop = FALSE]; do.call(rbind, lapply(0:(n - a), function(b) { k <- h[rowSums(h) <= n - a - b, , drop = FALSE]; cbind(a, b, k, n - a - b - rowSums(k)) })) })) }
exact <- function(n, q) { m <- comp(n); lw <- lfactorial(n) - rowSums(lfactorial(m)); f <- exp(lw + n * log(1 / 6))
  l <- 0; for (j in 1:6) l <- l + exp(lw + m[, j] * log(q) + (n - m[, j]) * log((1 - q) / 5)) / 6
  100 * (sum(f[l <= f]) + sum(l[l > f])) / 2 - 50 }
g4 <- exact(24, 1/4); g5 <- exact(24, 1/5)
sim <- function(n, q, M = 200000) { set.seed(n); a <- t(rmultinom(M, n, rep(1/6, 6))); b <- t(rmultinom(M, n, c(q, rep((1 - q) / 5, 5))))
  lr <- function(c) log(rowMeans(exp(c * log(6 * q) + (n - c) * log(6 * (1 - q) / 5)))); 50 * (mean(lr(a) <= 0) + mean(lr(b) > 0)) - 50 }
s30 <- sim(30, 1/4); ok("DiceLab, simulation against every outcome, 24 rolls, 1 time in 4", abs(sim(24, 1/4) - g4) < 0.4, sprintf("%.2f and %.2f", sim(24, 1/4), g4))
ok("DiceLab: 30 rolls cost 3 points and win back about 8 (1 time in 4)", s30 > 7 && s30 < 8.5, sprintf("%.1f", s30))
v <- sapply(c(50, 100, 150, 175, 200, 250, 300), function(n) sim(n, 1/4) - n / 10); ok("DiceLab: 150 to 200 rolls score best (1 time in 4)", max(v) == max(v[3:5]), paste(round(v, 1), collapse = " "))
w <- c(g5 - 2.4, sapply(c(10, 50, 100, 200, 500), function(n) sim(n, 1/5) - n / 10)); ok("DiceLab: no fixed number of rolls pays (1 time in 5)", all(w < 0), paste(round(w, 1), collapse = " "))
# TTestLab: the next smaller row has the larger t crit, so it never rejects too easily
for (d in c(39, 59, 119)) { r <- max(c(1:30, 40, 60, 120)[c(1:30, 40, 60, 120) <= d]); ok(sprintf("TTestLab: df %d takes row %d, %.3f, and the exact value is %.3f", d, r, qt(.975, r), qt(.975, d)), qt(.975, r) > qt(.975, d)) }
# DNAMixLR: alleles 0.1, 0.2, 0.15, 0.05; victim 1/2, suspect 3/3; theta 0; Hp V + S + 1 unknown, Hd V + 2 unknowns.  Every ordered draw.
p <- c(.1, .2, .15, .05); g1 <- as.matrix(expand.grid(1:4, 1:4)); hp <- sum(apply(g1, 1, function(x) if (4 %in% x) prod(p[x]) else 0))
g2 <- as.matrix(expand.grid(1:4, 1:4, 1:4, 1:4)); hd <- sum(apply(g2, 1, function(x) if (all(3:4 %in% x)) prod(p[x]) else 0)); ok("DNAMixLR: one more unknown gives an LR above 0", hp > 0 && hd > 0, sprintf("LR = %.4f at theta 0", hp / hd))
# FDAES: 11.74 (SD 0.9) and 100.54 (SD 5.16) have no age in common at 2 SD, and pool to 14.36
m <- c(11.74, 100.54); s <- c(.9, 5.16); ok("FDAES: the pool of the example, and its intervals", abs(weighted.mean(m, 1 / s^2) - 14.36) < 0.01 && m[1] + 2 * s[1] < m[2] - 2 * s[2], sprintf("%.2f", weighted.mean(m, 1 / s^2)))
# BayesTree: the NPV that read 1.000
npv <- .9999 * .95 / (.9999 * .95 + .0001 * .1); ok("BayesTree: the NPV at a prior of 0.0001 is below 1 and rounds to 1.000", npv < 1 && sprintf("%.3f", npv) == "1.000", sprintf("%.7f", npv))
cat(n, "numbers,", bad, "differ\n")
