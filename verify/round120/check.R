# check.R -- round 120: a few numbers of the programs, worked out by R's own functions
z <- function(n, a, b, tol) cat(sprintf("%-66s program %-10s R %-12s %s\n", n, format(a, digits=8), format(b, digits=8), if (abs(a-b) <= tol) "agrees" else "DIFFERS"))
# RTMLab: a group picked for its high counts keeps the proportion of its distance that is not luck (two normal parts)
set.seed(120); rt <- function(c, k=10, n=20000) { t <- matrix(rnorm(60*n), 60); a <- matrix(rnorm(60*n), 60); b <- matrix(rnorm(60*n), 60); y <- sqrt(1-c)*t+sqrt(c)*a; w <- sqrt(1-c)*t+sqrt(c)*b; i <- apply(y, 2, function(v) order(-v)[1:k]); j <- cbind(as.vector(i), rep(1:n, each=k)); mean(w[j])/mean(y[j]) }
z("RTMLab: help 2, at 50% luck the group keeps this much", .5, rt(.5), .01); z("RTMLab: at 0% luck no group falls", 1, rt(0, n=2000), 1e-9); z("RTMLab: at 100% luck nothing is kept", 0, rt(1), .01)
# TrussLab: the two equations of every joint, solved by R
tr <- function(t, x, P=50) {
  if (t == 1) { J <- rbind(cbind(4*0:6, 0), cbind(4*0:5+2, sqrt(12))); B <- rbind(cbind(1:6, 2:7), cbind(8:12, 9:13), cbind(1:6, 8:13), cbind(8:13, 2:7)) }
  else { J <- rbind(cbind(4*0:6, 0), cbind(4*1:5, 4)); B <- rbind(cbind(1:6, 2:7), cbind(8:11, 9:12), c(1, 8), if (t == 2) rbind(c(8, 3), c(9, 4), c(11, 4), c(12, 5)) else rbind(c(2, 9), c(3, 10), c(5, 10), c(6, 11)), c(7, 12), cbind(2:6, 8:12)) }
  n <- nrow(J); m <- nrow(B); A <- matrix(0, 2*n, 2*n); b <- numeric(2*n); i <- min(5, floor(x/4)); f <- x/4-i; b[2*(i+1)] <- P*(1-f); b[2*(i+2)] <- b[2*(i+2)]+P*f
  for (k in 1:m) { d <- J[B[k,2],]-J[B[k,1],]; d <- d/sqrt(sum(d^2)); p <- B[k,1]; q <- B[k,2]; A[(2*p-1):(2*p), k] <- d; A[(2*q-1):(2*q), k] <- -d }
  A[1, m+1] <- 1; A[2, m+2] <- 1; A[14, m+3] <- 1; solve(A, b) }
z("TrussLab: Warren, 50 kN in the middle, bottom bar 3", 72.2, tr(1, 12)[3], .05); z("TrussLab: Pratt, 50 kN at 13.5 m, bottom bar 3", 43.8, tr(2, 13.5)[3], .051); s <- tr(2, 13.5); z("TrussLab: the right support, 50 kN at 13.5 m", 28.13, s[length(s)], .0051)
# LorenzLab: the growth of a tiny gap (Runge-Kutta written in R, steps of 0.005)
r4 <- function(p, h, n, rho=28) { f <- function(p) c(10*(p[2]-p[1]), p[1]*(rho-p[3])-p[2], p[1]*p[2]-8/3*p[3]); for (i in 1:n) { a <- f(p); b <- f(p+h/2*a); c <- f(p+h/2*b); d <- f(p+h*c); p <- p+h/6*(a+2*b+2*c+d) }; p }
p <- r4(c(5, 5, 20), .005, 2000); s <- 0; q <- p+c(1e-7, 0, 0); for (i in 1:1500) { p <- r4(p, .005, 40); q <- r4(q, .005, 40); d <- q-p; g <- sqrt(sum(d^2)); s <- s+log10(g/1e-7); q <- p+d*1e-7/g }
z("LorenzLab: the gap is 10 times as wide after this much time", 2.5, 1500*.2/s, .15); z("LorenzLab: the cross, 6 root 2", sqrt(8/3*27), r4(rep(sqrt(8/3*27), 2) |> c(27), .005, 200)[1], 1e-6)
