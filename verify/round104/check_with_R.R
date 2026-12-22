# Round 104: the numbers the five Labs quote, from R alone.
sieve <- function(n) { s <- rep(TRUE, n); s[1] <- FALSE; for (i in 2:floor(sqrt(n))) if (s[i]) s[seq(i*i, n, i)] <- FALSE; s }
s <- sieve(200000); p <- which(s)
C2 <- prod(1 - 1/(p[-1]-1)^2)
hl <- function(a, b) 2*C2*integrate(function(t) 1/log(t)^2, a, b, rel.tol = 1e-10, subdivisions = 2000)$value
cat("Twin: expected pairs 2 to 100:", round(hl(2,100),3), " 2 to 100,000:", round(hl(2,1e5),3), "\n")
tw <- function(n) sum(s[1:(n-2)] & s[3:n]); cat("Twin: pairs to 100, 1,000, 10,000, 100,000:", sapply(c(100,1000,10000,100000), tw), "\n")
gp <- function(n) { q <- p[p <= n/2]; sum(s[n-q]) }
cat("Goldbach: pairs of 100, 1,000, 3,000, 20,000:", sapply(c(100,1000,3000,20000), gp), "\n")
q <- p[p <= 30000 & !(p %in% c(2,5))]; o <- table(q %% 10); cat("Race: last digits to 30,000:", o, " chi-square", round(chisq.test(o)$statistic,3), " p", round(chisq.test(o)$p.value,4), "\n")
sg <- numeric(5000); for (d in 1:5000) { i <- seq(d, 5000, d); sg[i] <- sg[i] + d }; k <- 1:5000
cat("Perfect: deficient, perfect, abundant to 5,000:", sum(sg < 2*k), sum(sg == 2*k), sum(sg > 2*k), "\n")
n <- 0:499; f <- n^2+n+41; pr <- sapply(f, function(v) all(v %% p[p <= sqrt(v)] != 0)); cat("Spiral: primes among n^2+n+41, n = 0 to 499:", sum(pr), "\n")
