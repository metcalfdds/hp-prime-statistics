# check.R -- round 112: a few numbers of the four programs, worked out by R's own functions
z <- function(n, a, b, tol) cat(sprintf("%-58s program %-12s R %-14s %s\n", n, format(a, digits=8), format(b, digits=8), if (abs(a-b) <= tol) "agrees" else "DIFFERS"))
# BiNorm3D: the CEP and the density
P <- function(R, p) integrate(function(x) dnorm(x) * (pnorm((sqrt(R^2-x^2)-p*x)/sqrt(1-p^2)) - pnorm((-sqrt(R^2-x^2)-p*x)/sqrt(1-p^2))), -R, R, rel.tol=1e-10)$value
for (q in list(c(0,1.177), c(.6,1.101), c(.9,.988), c(-.4,1.145))) z(sprintf("BiNorm3D: CEP at rho = %g", q[1]), q[2], uniroot(function(R) P(R,q[1])-.5, c(.3,2), tol=1e-10)$root, 5e-4)
z("BiNorm3D: peak at rho = 0.9", .365, 1/(2*pi*sqrt(1-.81)), 5e-4); z("BiNorm3D: inside k = 1", .39, pchisq(1,2), 5e-3)
# ErrorRate: the exact one-sided bound and the posterior
z("ErrorRate: 0 of 50, 95% bound", .0582, qbeta(.95, 1, 50), 5e-5); z("ErrorRate: 3 of 200, 95% bound", 0.0383, qbeta(.95, 4, 197), 6e-5)
# BayesLab: a flat prior with 6 of 8, as on its first page; the Wilson interval beside it
z("BayesLab: 6 of 8, lower end", .3999, qbeta(.025,7,3), 5e-5); z("BayesLab: 6 of 8, upper end", .9251, qbeta(.975,7,3), 5e-5); z("BayesLab: 6 of 8, below 0.5", .0898, pbeta(.5,7,3), 5e-5)
w <- prop.test(6,8,correct=FALSE)$conf.int; z("BayesLab: 6 of 8, Wilson, lower end", .4093, w[1], 5e-5); z("BayesLab: 6 of 8, Wilson, upper end", .9285, w[2], 5e-5)
# GlassLab: Table 18.1, the LR (10.13), Evett's coincidence probability, the page of errors
km <- rbind(c(30500,2217,4169,206,112,2.994,5.728,2.54,.542,1.086), c(30110,2150,4213,194,111,3.034,5.648,2.81,.68,1.056), c(30580,2226,4155,208,115,2.954,5.69,2.58,.89,1.13)); rm <- c(30400,2321,4590,240,112,2.4,5.8,3,.7,1.3)
m <- colMeans(km); s <- pmax(apply(km,2,sd), .03*m); z("GlassLab: elements outside, Table 18.1", 3, sum(abs(rm-m) > 4*s), 0); z("GlassLab: the smallest k", 6.62, max(abs(rm-m)/s), .01)
t <- readLines(file.path(Sys.getenv("REPO", "."), "programs/GlassLab_beta_ver04.txt"), encoding="UTF-8"); i <- grep("^glLE\\(\\)", t); b <- paste(t[i:(i+40)], collapse=" ")
g <- function(k) { x <- sub(paste0("^.*?", k, " := \\{"), "", b, perl=TRUE); as.numeric(strsplit(sub("\\}.*", "", x), ",")[[1]]) }
Z <- rep(g("glZ"), g("glZc")); S <- sd(Z)
LR <- function(x,mm,y,n,sg,la) { h <- (la*S)^2; w <- (mm*x+n*y)/(mm+n); k <- function(t,v) mean(dnorm(t,Z,sqrt(v))); dnorm(x,y,sg*sqrt(1/mm+1/n))*k(w,sg^2/(mm+n)+h)/(k(x,sg^2/mm+h)*k(y,sg^2/n+h)) }
z("GlassLab: LR, common glass", 54.35, LR(1.518,10,1.51801,5,.00004,.05), 5e-3); z("GlassLab: LR, rare glass", 2297, LR(1.52,10,1.52001,5,.00004,.05), .5)
z("GlassLab: coincidence at 1.518", .0304, mean(pnorm((1.518-Z)/(.00004/sqrt(5))+1.96*sqrt(1.5))-pnorm((1.518-Z)/(.00004/sqrt(5))-1.96*sqrt(1.5))), 5e-5)
E1 <- function(d,r,sg,k) { D <- log(1+d/100); T <- sg*sqrt(2/r); integrate(function(u) { q <- pmax(sg*sqrt(qchisq(u,r-1)/(r-1)), .03); pnorm((k*q-D)/T)-pnorm((-k*q-D)/T) }, 0, 1, rel.tol=1e-8, subdivisions=2000)$value }
for (q in list(c(5,.993), c(10,.882), c(15,.564), c(20,.300), c(30,.080))) z(sprintf("GlassLab: called the same at %g%%", q[1]), q[2], E1(q[1],3,.04,4), 5.1e-4)
