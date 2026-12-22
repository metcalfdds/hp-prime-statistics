# check.R -- round 118: a few numbers of the programs, worked out by R's own functions
z <- function(n, a, b, tol) cat(sprintf("%-66s program %-10s R %-12s %s\n", n, format(a, digits=8), format(b, digits=8), if (abs(a-b) <= tol) "agrees" else "DIFFERS"))
# FishLab: the tags in the second net are hypergeometric
rl <- function(M, C, R) (M+1)*(C+1)/(R+1)-1; ex <- function(N, M, C) sum(dhyper(0:min(M,C), M, N-M, C)*rl(M, C, 0:min(M,C))); w <- function(N, M, C) { e <- rl(M, C, 0:min(M,C)); 100*sum(dhyper(0:min(M,C), M, N-M, C)[abs(e-N) <= .2*N]) }
z("FishLab: average guess, 200 fish, nets 40 and 40", 200, ex(200,40,40), .05); z("FishLab: average guess, 500 fish, nets 40 and 40", 487.0, ex(500,40,40), .05); z("FishLab: average guess, 2,000 fish, nets 40 and 40", 1151.1, ex(2000,40,40), .05)
z("FishLab: average guess, 1,000 fish, nets 10 and 10", 114.1, ex(1000,10,10), .05); z("FishLab: no guess above, nets 10 and 10", 120, max(rl(10,10,0:10)), 1e-9)
# NetLab: the cab, summed over the 16 rows, and Table 13.8
g <- expand.grid(F=1:2, C=1:2, W=1:2, K=1:2); p <- with(g, c(.8,.2)[F]*ifelse(C==1, c(.7,.3)[F], c(.3,.7)[F])*ifelse(W==1, c(.8,.3)[C], c(.2,.7)[C])*ifelse(K==1, c(.9,.1)[C], c(.1,.9)[C])); o <- function(i) sum(p[i & g$C==2])/sum(p[i & g$C==1])
z("NetLab: odds of blue before", 1/1.6316, o(TRUE), 1e-4); z("NetLab: odds of blue, witness blue", 2.1452, o(g$W==2), 5e-5); z("NetLab: odds of blue, witness and flake blue", 19.306, o(g$W==2 & g$K==2), 5e-3); z("NetLab: LR of the witness", 3.5, o(g$W==2)/o(TRUE), 1e-9)
z("NetLab: Table 13.8, row 2", 20000, 2/(1e-9+1e-4*(1-1e-9)), 1); z("NetLab: Table 13.8, row 8", 9.9, .001/(1e-6+1e-4*(1-1e-6)), .05)
# CorrLab: Fisher's limits by cor.test
set.seed(118); ct <- function(r, n) { u <- as.numeric(scale(rnorm(n))); v <- as.numeric(scale(resid(lm(rnorm(n) ~ u)))); cor.test(u, r*u+sqrt(1-r^2)*v)$conf.int }
z("CorrLab: r 0.60, 30 points, lower limit", .31, ct(.6,30)[1], .005); z("CorrLab: r 0.60, 30 points, upper limit", .79, ct(.6,30)[2], .005); z("CorrLab: r 0.60, 10 points, lower limit", -.05, ct(.6,10)[1], .005); z("CorrLab: r 0.60, 10 points, upper limit", .89, ct(.6,10)[2], .005)
z("CorrLab: the r of help page 2, squared", .64, .8^2, 1e-9)
# MandelLab: the steps of a point, straight from z^2 + c
st <- function(c, it) { zz <- 0+0i; for (n in 0:(it-1)) { if (Mod(zz) > 2) return(n); zz <- zz^2+c }; it }
x <- -.75+((0:39)*8-159.5)*.012; y <- -((0:23)*8-95.5)*.012; z("MandelLab: black blocks of the first pass, whole set, 64 steps", 161, sum(outer(x, y, Vectorize(function(a, b) st(complex(real=a, imaginary=b), 64) == 64))), 0)
