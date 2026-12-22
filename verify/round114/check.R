# check.R -- round 114: a few numbers of the four programs, worked out by R's own functions
z <- function(n, a, b, tol) cat(sprintf("%-58s program %-12s R %-14s %s\n", n, format(a, digits=8), format(b, digits=8), if (abs(a-b) <= tol) "agrees" else "DIFFERS"))
# LineupLab: the US lineups of the study, confidence 90 and 100
k <- c(25,14); f <- c(17,8)/6; h <- sum(k)/571; q <- sum(f)/577
z("LineupLab: right at 90 to 100, 50% guilty (%)", 90.4, 100*h/(h+q), .05); z("LineupLab: right at 90 to 100, 25% guilty (%)", 75.9, 100*h/(h+3*q), .05)
# ProfileLab: Lucy's stain, with and without theta; a search among 18 million
g <- function(p, q=NULL, t=0) { d <- (1+t)*(1+2*t); if (is.null(q)) (2*t+(1-t)*p)*(3*t+(1-t)*p)/d else 2*(t+(1-t)*p)*(t+(1-t)*q)/d }
p <- function(t) g(.006,.094,t)*g(.3,NULL,t)*g(.232,.026,t)
z("ProfileLab: 1 in, by the product rule", 816502, 1/p(0), .5); z("ProfileLab: 1 in, theta 0.03", 39799, 1/p(.03), .5)
z("ProfileLab: at least one match, 100,000 at 1 in 1E9", 1e-4, pbinom(0, 1e5, 1e-9, lower.tail=FALSE), 5e-7); z("ProfileLab: matches among 18 million, at least one", 1, pbinom(0, 18e6, p(0), lower.tail=FALSE), 1e-4)
# SampleLab: a bar of the normal model, the spread of 200 re-runs, the possible samples
z("SampleLab: the model's count from 100 to 120", 20.4, 50*(pnorm(120,100,15)-.5), .05); z("SampleLab: samples of 10 from 100", 1.731e13, choose(100,10), 5e9)
z("SampleLab: first bar of the exponential", 31.6, 50*pexp(10,1/10), .05)
# AgreeLab: the MS diagnoses, Shrout and Fleiss's judges, the peak flow meters
m <- matrix(c(38,5,0,1,33,11,3,0,10,14,5,6,3,7,3,10), 4, byrow=TRUE); P <- m/sum(m); e <- sum(rowSums(P)*colSums(P)); z("AgreeLab: kappa, Winnipeg", .208, (sum(diag(P))-e)/(1-e), 5e-4)
y <- matrix(c(9,2,5,8,6,1,3,2,8,4,6,8,7,1,2,6,10,5,6,9,6,2,4,7), 6, byrow=TRUE); d <- data.frame(y=c(y), t=factor(rep(1:6,4)), j=factor(rep(1:4,each=6))); a <- anova(lm(y~t+j, d))$"Mean Sq"
z("AgreeLab: ICC(2,1), Shrout and Fleiss", .290, (a[1]-a[3])/(a[1]+3*a[3]+4*(a[2]-a[3])/6), 5e-4); z("AgreeLab: ICC(3,k), Shrout and Fleiss", .909, (a[1]-a[3])/a[1], 5e-4)
w <- matrix(c(494,512,395,430,516,520,434,428,476,500,557,600,413,364,442,380,650,658,433,445,417,432,656,626,267,260,478,477,178,259,423,350,427,451), ncol=2, byrow=TRUE); D <- w[,1]-w[,2]; s <- sd(D); n <- 17
z("AgreeLab: bias, peak flow", -2.118, mean(D), 5e-4); z("AgreeLab: upper limit", 73.86, mean(D)+1.96*s, 5e-3); z("AgreeLab: SE of a limit (1999)", 16.40, s*sqrt(1/n+1.96^2/(2*(n-1))), 5e-3)
b <- summary(lm(D ~ rowMeans(w)))$coefficients[2,]; z("AgreeLab: slope of d on the mean", .0287, b[[1]], 5e-5); z("AgreeLab: its p-value", .7495, b[[4]], 5e-5)
