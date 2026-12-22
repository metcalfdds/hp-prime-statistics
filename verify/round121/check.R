# check.R -- round 121: a few numbers of the programs, worked out by R's own functions
z <- function(n, a, b, tol) cat(sprintf("%-66s program %-10s R %-12s %s\n", n, format(a, digits=8), format(b, digits=8), if (abs(a-b) <= tol) "agrees" else "DIFFERS"))
# RateLab: rates, and how often the extreme town is a small one
z("RateLab: Maple's rate, 130 of 7,900", 1646, 130/7900*1e5, .5); z("RateLab: 710 burglaries among 1,000 people, 1 for every", 1.4, 1000/710, .05)
set.seed(121); n <- 20000; P <- matrix(10^(3+3*runif(40*n)), n); X <- matrix(rpois(40*n, P/200), n)/P*1e5; i <- max.col(X); z("RateLab: 'nearly always' small, the town with the highest rate", 1, mean(P[cbind(1:n, i)] < 30000), .02)
# SeriesLab: lm for one series, and how far the jump strays
m <- 1:48; d <- as.numeric(m >= 25); j <- replicate(4000, { y <- round(100-.5*(m-24.5)+4*rnorm(48)); c(coef(lm.fit(cbind(1, m, d), y))[3], mean(y[25:48])-mean(y[1:24])) })
z("SeriesLab: the average after is lower at the start by about", 12, -mean(j[2,]), .1); z("SeriesLab: 'usually within 4', part of the series", .92, mean(abs(j[1,]) <= 4), .02); z("SeriesLab: the middles of the two stretches are this far apart", 24, mean(25:48)-mean(1:24), 1e-12)
# ChaosLab: the fractions at which the copies just touch
f <- function(n) { k <- 0:floor(n/4); s <- sum(cos(2*pi*k/n)); 1-1/(2*s) }
z("ChaosLab: the pentagon's fraction", .618, f(5), .0005); z("ChaosLab: the hexagon's fraction", 2/3, f(6), 1e-9)
# SpatterLab: one stain, and a drop with gravity by uniroot
z("SpatterLab: length of a stain 4 mm wide at 10 degrees, mm", 23.0, 4/sin(10*pi/180), .05); z("SpatterLab: W / L at 30 degrees", .5, sin(pi/6), 1e-9)
h <- 60; dd <- 80; v <- 700; g <- 980.665; T <- uniroot(function(T) h+T*dd-g*dd^2*(1+T^2)/(2*v^2), c(-h/dd-.5, 1), tol=1e-12)$root; a <- g*dd^2/(2*v^2); z("SpatterLab: string above the source, 80 cm away at 700 cm/s, cm", a*(1+T^2), dd*-(T-g*dd*(1+T^2)/v^2)-h, 1e-6)
