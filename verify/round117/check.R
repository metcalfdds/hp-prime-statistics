# check.R -- round 117: a few numbers of the programs, worked out by R's own functions
z <- function(n, a, b, tol) cat(sprintf("%-66s program %-10s R %-12s %s\n", n, format(a, digits=8), format(b, digits=8), if (abs(a-b) <= tol) "agrees" else "DIFFERS"))
# ConfoundLab: towns and districts made with cor(u, v) = 0 inside each group, as the program makes them
mk <- function(G, n) do.call(rbind, lapply(1:G, function(g) { u <- rnorm(n); u <- as.numeric(scale(u)); v <- as.numeric(scale(resid(lm(rnorm(n) ~ u)))); data.frame(g=g, u=u, v=v) }))
set.seed(117); t3 <- mk(3, 20); twn <- function(a, b) { x <- a*(t3$g-2)+t3$u; y <- a*(t3$g-2)+b*t3$u+sqrt(1-b^2)*t3$v; c(cor(x, y), cor(resid(lm(x ~ factor(t3$g))), resid(lm(y ~ factor(t3$g))))) }
z("ConfoundLab: pull 2.0, tie 0, all 60 towns", .74, twn(2,0)[1], .005); z("ConfoundLab:   inside one size", 0, twn(2,0)[2], 1e-9); z("ConfoundLab: pull 3.0, tie -0.50, all 60 towns", .79, twn(3,-.5)[1], .0051); z("ConfoundLab: pull 0.1, tie 0.90, all 60 towns", .90, twn(.1,.9)[1], .005)
d5 <- mk(5, 12); x <- .5*(d5$g-3)+d5$u; y <- .5*(d5$g-3)-.8*d5$u+.6*d5$v
z("ConfoundLab: all 60 people", -.16, cor(x, y), .005); z("ConfoundLab: averages of the districts", 1, cor(tapply(x, d5$g, mean), tapply(y, d5$g, mean)), 1e-9); z("ConfoundLab: inside a district", -.8, cor(resid(lm(x ~ factor(d5$g))), resid(lm(y ~ factor(d5$g)))), 1e-9)
# TippettLab: Cllr, the isotonic fit of stats::isoreg, and logistic regression by glm
q <- function(n) qnorm((1:n-.5)/n); S1 <- sqrt(3/log(10)); st <- function(m, d, s) list(x=m+s*q(100), y=d+s*q(400)); cl <- function(p) (mean(log2(1+10^-p$x))+mean(log2(1+10^p$y)))/2
P <- list(st(1.5,-1.5,S1), st(2.5,-.5,S1), st(3,-3,2*S1), st(.75,-.75,S1/2), st(.5,-.5,sqrt(1/log(10))), st(0,0,0), st(-1.5,1.5,S1)); A <- c(.326,.592,.408,.400,.674,1,5.309)
for (i in 1:7) z(paste("TippettLab: Cllr of practice set", i), A[i], cl(P[[i]]), .0005)
mn <- function(p) { v <- c(p$x, p$y); k <- rep(1:0, c(100, 400)); o <- order(v); f <- isoreg(k[o])$yf; s <- k[o] == 1; (mean(log2(1+(1-f[s])/f[s]*100/400))+mean(log2(1+f[!s]/(1-f[!s])*400/100)))/2 }
z("TippettLab: Cllr min of set 1 (isoreg)", .306, mn(P[[1]]), .0005); z("TippettLab: Cllr min of set 5 (isoreg)", .657, mn(P[[5]]), .0005)
g <- function(p) { k <- rep(1:0, c(100, 400)); u <- c(p$x, p$y)*log(10); m <- suppressWarnings(glm(k ~ u, family=binomial, weights=rep(c(1/100, 1/400), c(100, 400)), control=list(epsilon=1e-14, maxit=100))); c(coef(m)[1]/log(10), coef(m)[2]) }
z("TippettLab: Calibrate, set 2, the shift", -1.008, g(P[[2]])[[1]], .0005); z("TippettLab: Calibrate, set 2, the stretch", 1.008, g(P[[2]])[[2]], .0005)
# FieldLab: Coulomb's law
k <- 8.9875517923e9; z("FieldLab: E in N/C, 1 cm from 1 nC", 89900, k*1e-9/.01^2, 50); z("FieldLab: V in volts, 1 cm from 1 nC", 899, k*1e-9/.01, .5)
r1 <- c(60,-56)*5e-4; r2 <- c(-60,-56)*5e-4; E <- k*(2e-9*r1/sum(r1^2)^1.5-1e-9*r2/sum(r2^2)^1.5); z("FieldLab: E of +2 and -1 nC at the probe (160, 60)", 12300, sqrt(sum(E^2)), 50); z("FieldLab: V there", 219, k*(2e-9/sqrt(sum(r1^2))-1e-9/sqrt(sum(r2^2))), .5)
