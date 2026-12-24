# check.R -- BloodLab's numbers worked out in R, apart from the program (base R only).
#   Rscript verify/bloodlab_ver01/check.R        writes ref_BloodLab.csv and prints what it finds
# The verify script reads ref_BloodLab.csv and asks the program for the same numbers.
args <- commandArgs(FALSE); here <- dirname(sub("--file=", "", args[grep("--file=", args)]))
up <- function(x, d) { q <- 10^d; sign(x) * floor(abs(x) * q + 0.5 + 1e-9) / q }     # rounds a half away from zero
deg <- 180 / pi
ang <- function(r) asin(pmin(1, pmax(0, r))) * deg
go <- function(W, L, s, t) {
  r <- up(W / L, 4); sr <- up(sqrt(up(s / L, 4)^2 + up(r * t / L, 4)^2), 4); m <- up(1.96 * sr, 4)
  data.frame(W, L, s, t, r, sr, m, A = up(ang(r), 1), lo = up(ang(r - m), 1), hi = up(ang(r + m), 1))
}
# ---- 1. the reference table: ordinary and unusual entries ----
set.seed(20261224)
n <- 400
W <- up(runif(n, 2, 11), 1); L <- up(W / sin(runif(n, 10, 90) / deg), 1)
D <- data.frame(W, L, s = rep(c(.1, .3), n / 2), t = rep(c(.2, .4), n / 2))
D <- rbind(D, data.frame(
  W = c(0.1, 0.1, 500, 500, 5, 5, 5, 5, 4, 0.5, 0.5, 10, 10, 1, 4.999, 500),
  L = c(0.1, 5000, 500, 5000, 5, 5, 5.001, 5.1, 8, 20, 0.5, 9.9, 9.6, 5000, 5, 5000),
  s = c(.025, .025, 125, 125, 0, .1, .1, 1.25, .1, .5, .5, .1, .1, .25, 0, 0.001),
  t = c(.01, 500, 50, 500, .1, 0, .1, 0, .2, .5, .5, .2, .2, 0, .001, 0)))
ref <- do.call(rbind, Map(go, D$W, D$L, D$s, D$t))
write.csv(ref, file.path(here, "ref_BloodLab.csv"), row.names = FALSE)
cat("reference rows:", nrow(ref), "\n")
# ---- 2. the SD of W/L against the delta method's derivatives, taken numerically ----
g <- function(W, L) W / L; h <- 1e-5
nd <- with(D[1:n, ], sqrt((s * (g(W + h, L) - g(W - h, L)) / (2 * h))^2 + (t * (g(W, L + h) - g(W, L - h)) / (2 * h))^2))
cat("SD of W/L, largest gap from numerical derivatives:", signif(max(abs(nd - ref$sr[1:n])), 3), "(rounding to 4 decimals allows about 0.0001)\n")
# ---- 3. does the 95% margin hold the true angle 95% of the time?  Stains as the program makes them ----
cov <- NULL
for (rough in 0:1) for (A in seq(12, 88, 2)) for (f in c(.75, 1)) {
  W0 <- round(min(110, 130 * sin(A / deg)) * f) / 10; L0 <- W0 / sin(A / deg)
  s <- c(.1, .3)[rough + 1]; t <- c(.2, .4)[rough + 1]; k <- 40000
  w <- W0 + s * rnorm(k); l <- L0 + t * rnorm(k); r <- w / l; sr <- sqrt((s / l)^2 + (r * t / l)^2)
  cov <- rbind(cov, data.frame(rough, A, f, p = mean(ang(r - 1.96 * sr) <= A & A <= ang(r + 1.96 * sr))))
}
for (r in 0:1) cat(c("smooth", "rough")[r + 1], "surface: the margin holds the true angle", paste0(format(100 * range(cov$p[cov$rough == r]), digits = 4), "%", collapse = " to "), "of the time, average", format(100 * mean(cov$p[cov$rough == r]), digits = 4), "%\n")
# ---- 4. the student's own marks at the largest SDs that the form takes: a quarter of W, a tenth of L ----
own <- sapply(c(10, 30, 50, 70, 85), function(A) { W0 <- 5; L0 <- W0 / sin(A / deg); k <- 200000; w <- W0 + 1.25 * rnorm(k); l <- L0 * (1 + .1 * rnorm(k)); r <- w / l
  sr <- sqrt((1.25 / l)^2 + (r * .1 * L0 / l)^2); 100 * mean(ang(r - 1.96 * sr) <= A & A <= ang(r + 1.96 * sr)) })
cat("largest SDs, 10, 30, 50, 70, 85 degrees:", format(own, digits = 4), "%\n")
# ---- 5. the fit 0.055: the ten examiners' SDs in W/L ----
a <- c(30, 45, 60, 75); sds <- c(3, 5, 6.3, 13)
cat("SD of W/L that each SD in degrees stands for:", signif(sds / deg * cos(a / deg), 3), " mean", signif(mean(sds / deg * cos(a / deg)), 3), "\n")
# ---- 6. what five people's readings do to 90 degrees: W/L is never above 1, so every error goes one way ----
r <- 1 + .055 * rnorm(1e6); cat("a stain at 90 degrees with W/L off by 0.055: average reading", format(mean(ang(pmin(r, 1 / pmax(r, 1e-9)))), digits = 4), "degrees\n")
# ---- 7. the bullet hole: how far apart the ends of the margin are ----
chord <- function(lo, hi, d) sqrt((d * sin(hi / deg) - d * sin(lo / deg))^2 + (d * cos(hi / deg) - d * cos(lo / deg))^2)
b <- go(9, up(9 / sin(40 / deg), 1), .3, .3); cat("9 mm at 40 degrees:", unlist(b), " apart at 5 m:", up(chord(b$lo, b$hi, 5), 2), "\n")
