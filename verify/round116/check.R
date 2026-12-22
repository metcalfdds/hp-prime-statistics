# check.R -- round 116: a few numbers of three of the four programs, worked out by R's own functions
z <- function(n, a, b, tol) cat(sprintf("%-62s program %-10s R %-12s %s\n", n, format(a, digits=8), format(b, digits=8), if (abs(a-b) <= tol) "agrees" else "DIFFERS"))
# CoinLab: runs by the step matrix of the present run, switches by the binomial, and the two clues by simulation
P6 <- function(n, s) { T <- matrix(0, 6, 6); T[1:5,1] <- s; for (j in 1:5) T[j,j+1] <- 1-s; T[6,6] <- 1; v <- c(1,0,0,0,0,0); for (i in 2:n) v <- v %*% T; v[6] }
z("CoinLab: 200 flips, a run of 6 or more, percent", 96.5, 100*P6(200,.5), .05); z("CoinLab: 50 flips", 54.4, 100*P6(50,.5), .05); z("CoinLab: 400 flips", 99.9, 100*P6(400,.5), .05); z("CoinLab: a careful fake of 200, in 100", 71, 100*P6(200,.6), .5)
z("CoinLab: 86 to 113 switches, 19 times in 20", .95, sum(dbinom(86:113,199,.5)), .005)
set.seed(116); one <- function(s) { x <- runif(199) < s; r <- rle(c(TRUE, x)); c(max(diff(c(which(c(TRUE,x)), 201))), sum(x)) }
R <- replicate(20000, one(.5)); F <- replicate(20000, one(.6)); u <- ifelse(R[1,] != F[1,], R[1,] > F[1,], ifelse(R[2,] != F[2,], R[2,] < F[2,], .5))
z("CoinLab: the rule is right, in 100 pairs (20,000 simulated)", 84, 100*mean(u), 1.3); z("CoinLab: the real list has fewer switches, in 100 pairs", 98, 100*mean(R[2,] < F[2,]), 1)
# IDLab: the paper's numbers
sx <- (427/432)/((427/432+7/361)/2); b <- 2092/7270; h <- dnorm(476, 466+b*(1829-1725), sqrt(798-2092^2/7270)); m <- dnorm(476, 466+b*(1743-1725), sqrt(5225/7270*798)); w <- dnorm(476, 466+b*(1612-1725), sqrt(4303/7270*798))
s <- h/((m+w)/2); o <- .0381/.0237*29153*8147/258; both <- 427/432*h/((427/432*m+7/361*w)/2)
z("IDLab: LR of sex", 1.96, sx, .005); z("IDLab: LR of stature, 476 mm", 1.09, s, .005); z("IDLab: the two multiplied", 2.13, sx*s, .005); z("IDLab: the two taken together", 1.26, both, .005)
z("IDLab: the product, in millions", 3.16, sx*s*o/1e6, .005); z("IDLab: the product with the two together, in millions", 1.87, both*o/1e6, .005); z("IDLab: with N = 40,479, percent", 98.7, 100*sx*s*o/(sx*s*o+40478), .05); z("IDLab: with the two together, percent", 97.9, 100*both*o/(both*o+40478), .05)
# MeasureLab: reliability is a proportion of the variance; r as measured
n <- 1e6; x <- rnorm(n); y <- .6*x+.8*rnorm(n); e <- sqrt(.4/.6); X <- x+e*rnorm(n); Y <- y+e*rnorm(n)
z("MeasureLab: r as measured, 0.60 and 0.60 (a million simulated)", .36, cor(X,Y), .004); z("MeasureLab: proportion of the variance that is true score", .60, var(x)/var(X), .004); z("MeasureLab: proportion of the standard deviation", .77, sd(x)/sd(X), .008)
