# check.R -- round 119: a few numbers of the programs, worked out by R's own functions
z <- function(n, a, b, tol) cat(sprintf("%-66s program %-10s R %-12s %s\n", n, format(a, digits=8), format(b, digits=8), if (abs(a-b) <= tol) "agrees" else "DIFFERS"))
# GraphLab
lf <- function(v, ax) ((v-1000)/(1000-ax))/((v-1000)/1000)
z("GraphLab: lie factor, axis from 20", 1.02, lf(1050, 20), .005); z("GraphLab: lie factor, axis from 980", 50, lf(1050, 980), 1e-9); z("GraphLab: twice the area is how many times as tall", 1.41, sqrt(2), .005); z("GraphLab: lie factor of 3.0 times, by height", 4, (3^2-1)/(3-1), 1e-9)
# HotSpotLab: the busiest of 36 squares under 72 random dots, exactly (counts are Poisson(2) given their sum)
pm <- function(m) { p <- 1; for (i in 1:36) p <- convolve(p, rev(dpois(0:m, 2)), type="open"); p[73]/dpois(72, 72) }
z("HotSpotLab: 6 dots or more in the busiest square, % of maps", 44.6, 100*(1-pm(5)), .2); z("HotSpotLab: 4 dots or fewer, % of maps", 10.6, 100*pm(4), .05)
# MontyLab: every car, and every choice of the host; you pick door 1
ex <- function(n, know) { st <- sw <- 0; for (car in 1:n) for (left in 2:n) { p <- if (know && car != 1) as.numeric(left == car) else 1/(n-1); if (car == 1) st <- st+p/n else if (left == car) sw <- sw+p/n }; c(st, sw)/(st+sw) }
z("MontyLab: staying, 3 doors, the host knows", 1/3, ex(3, TRUE)[1], 1e-9); z("MontyLab: switching, 10 doors, the host knows", .9, ex(10, TRUE)[2], 1e-9); z("MontyLab: staying, 3 doors, the host guesses", .5, ex(3, FALSE)[1], 1e-9)
# RRLab: the margin of the estimate, from the binomial's own variance
mg <- function(t, p, n=200) { l <- p*t+1-p; k <- 0:n; e <- (k/n-(1-p))/p; w <- dbinom(k, n, l); 196*sqrt(sum(w*e^2)-sum(w*e)^2) }
z("RRLab: give or take, everyone gets the question", 5.5, mg(.2, 1), .05); z("RRLab: give or take, a coin", 13.6, mg(.2, .5), .05); z("RRLab: give or take, 1 person in 5", 25.4, mg(.2, .2), .05); z("RRLab: help 2, 124 of 200 say yes", 24, 100*(124/200-.5)/.5, 1e-9)
