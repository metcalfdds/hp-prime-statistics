# disprolab.R -- DisproLab in R: disproportionality and rate comparisons for
# two groups, the stage-by-stage Relative Rate Index (RRI), and rates adjusted
# for age.  The R twin of the HP Prime program DisproLab (beta ver01) and of
# python/disprolab.py; the three give the same numbers
# (verify/round91/check_python_r_v1.py compares this file with the Python one).
#
# Roger D. Metcalf, 2026.  Written with AI assistance: the concept, direction
# and decisions are Roger D. Metcalf's; the code, drafting and source-checking
# were done with Claude Opus 5.5 (Anthropic), December 2026.  This file was
# written from the Python version's header and functions, as a demonstration
# that an AI assistant can carry one of our Statisticles into another language.
#
# FREE FOR EDUCATIONAL AND PERSONAL USE.  Keep this header with the file and
# credit the author if you pass it on.  Not for sale or commercial
# redistribution.  Provided as is, with no warranty: check any result you
# intend to rely on.
# DISCLAIMER: a teaching and demonstration aid.  Not validated for forensic,
# clinical or legal use; do not rely on its results for legal purposes.
#
# Use it (base R only, no packages):
#   source("disprolab.R")
#   r <- two_groups(10000, 500, 90000, 500)   # Group A 10% of people, 50% of counts
#   r$RR; c(r$RR_lo, r$RR_hi)                   # 9, and 7.951 to 10.19
#   show_two(r)                                 # the whole table
#   show_stages(stages(10000, 90000, c(500, 400, 120, 280, 180, 40),
#                      c(500, 350, 70, 210, 140, 20)))
#   show_adjusted(adjusted(EXAMPLE_STRATA))
#   disprolab_menu()                            # menus and prompts, as on the calculator
# Or from a terminal:  Rscript disprolab.R
#
# THE METHODS are the ones listed at the top of python/disprolab.py and in the
# Prime program's header: the disproportionality index (DI), rates, the rate
# ratio with a CI on the log scale (counts as Poisson), the rate difference, the
# excess counts and the PAF (Levin 1953), the chi-square of proportionality,
# the Lorenz curve and Gini; OJJDP's Relative Rate Index, each stage over the
# stage that feeds it (Katz's log CI); and direct standardization, the SIR
# (exact Poisson limits up to 1,000 counts, Byar's approximation above), and
# the Mantel-Haenszel rate ratio with Greenland and Robins's (1985) CI.

z_for <- function(alpha) qnorm(1 - alpha / 2)

# ---------------------------------------------------------------- two groups
two_groups <- function(nA, a, nB, b, unit = 1000, alpha = 0.05) {
  # as.numeric: R keeps a whole number read from a file as an integer, and the
  # product of two integers above about 2.1 billion is NA (an overflow), so the
  # counts are made ordinary numbers before any arithmetic
  nA <- as.numeric(nA); a <- as.numeric(a); nB <- as.numeric(nB); b <- as.numeric(b)
  stopifnot(nA > 0, nB > 0, a > 0, b > 0)
  N <- nA + nB; M <- a + b
  pA <- nA / N; pB <- nB / N
  cA <- a / M;  cB <- b / M
  z <- z_for(alpha)
  rA <- a / nA * unit; rB <- b / nB * unit
  RR <- rA / rB
  se_ln <- sqrt(1 / a + 1 / b)
  RD <- rA - rB
  se_rd <- sqrt(a / nA^2 + b / nB^2) * unit
  expected_A <- nA * b / nB                  # Group A's count at Group B's rate
  excess <- a - expected_A
  EA <- M * pA; EB <- M * pB
  chi2 <- (a - EA)^2 / EA + (b - EB)^2 / EB
  # the Lorenz curve: the groups in the order of their rates, lowest first
  if (rA >= rB) { lx <- c(0, pB, 1); ly <- c(0, cB, 1) } else { lx <- c(0, pA, 1); ly <- c(0, cA, 1) }
  gini <- 1 - sum(diff(lx) * (head(ly, -1) + tail(ly, -1)))
  list(nA = nA, a = a, nB = nB, b = b, unit = unit, alpha = alpha, z = z,
       pA = pA, pB = pB, cA = cA, cB = cB, DIA = cA / pA, DIB = cB / pB,
       rA = rA, rB = rB, RR = RR, RR_lo = RR * exp(-z * se_ln), RR_hi = RR * exp(z * se_ln),
       RD = RD, RD_lo = RD - z * se_rd, RD_hi = RD + z * se_rd,
       expected_A = expected_A, excess = excess, PAF = excess / M,
       levin = pA * (RR - 1) / (1 + pA * (RR - 1)),
       EA = EA, EB = EB, chi2 = chi2,
       p = pchisq(chi2, df = 1, lower.tail = FALSE),     # an upper tail, never 1 - CDF
       zstat = sign(a - EA) * sqrt(chi2), lorenz_x = lx, lorenz_y = ly, gini = gini)
}

# ---------------------------------------------------------------- stages
STAGE_NAMES <- c("Arrests", "Referrals", "Detentions", "Petitions", "Adjudications", "Placements")
STAGE_BASE  <- c(1, 2, 3, 3, 5, 6)           # the place of each stage's base in c(people, the six stages)
STAGE_BASE_NAMES <- c("people", "arrests", "referrals", "referrals", "petitions", "adjudications")
STAGE_MULT  <- c(1000, 100, 100, 100, 100, 100)

stages <- function(popA, popB, countsA, countsB, alpha = 0.05) {
  z <- z_for(alpha)
  allA <- as.numeric(c(popA, countsA)); allB <- as.numeric(c(popB, countsB))
  out <- data.frame(stage = STAGE_NAMES, per = paste(formatC(STAGE_MULT, format = "d", big.mark = ","), STAGE_BASE_NAMES),
                    rA = NA_real_, rB = NA_real_, RRI = NA_real_, lo = NA_real_, hi = NA_real_,
                    stringsAsFactors = FALSE)
  for (k in 1:6) {
    a <- allA[k + 1]; nA <- allA[STAGE_BASE[k]]
    b <- allB[k + 1]; nB <- allB[STAGE_BASE[k]]
    if (nA > 0) out$rA[k] <- a / nA * STAGE_MULT[k]
    if (nB > 0) out$rB[k] <- b / nB * STAGE_MULT[k]
    if (!is.na(out$rA[k]) && !is.na(out$rB[k]) && out$rB[k] > 0) {
      out$RRI[k] <- out$rA[k] / out$rB[k]
      if (a > 0) {
        se <- sqrt(max(0, 1 / a - 1 / nA + 1 / b - 1 / nB))
        out$lo[k] <- out$RRI[k] * exp(-z * se)
        out$hi[k] <- out$RRI[k] * exp(z * se)
      }
    }
  }
  out$sig <- !is.na(out$lo) & (out$lo > 1 | out$hi < 1)
  out
}

# ---------------------------------------------------------------- adjusted
# The limits of a (1 - alpha) interval for the mean of a Poisson count O:
# exact (the chi-square quantiles) up to 1,000, Byar's approximation above.
poisson_limits <- function(O, alpha = 0.05) {
  if (O <= 1000) {
    c(qchisq(alpha / 2, 2 * O) / 2, qchisq(1 - alpha / 2, 2 * O + 2) / 2)
  } else {
    z <- z_for(alpha)
    c(O * (1 - 1 / (9 * O) - z / (3 * sqrt(O)))^3,
      (O + 1) * (1 - 1 / (9 * (O + 1)) + z / (3 * sqrt(O + 1)))^3)
  }
}

# strata: a matrix with one row an age group and the columns
# people of A, count of A, people of B, count of B
adjusted <- function(strata, unit = 1000, alpha = 0.05) {
  z <- z_for(alpha)
  strata <- matrix(as.numeric(strata), ncol = 4)
  nAi <- strata[, 1]; ai <- strata[, 2]; nBi <- strata[, 3]; bi <- strata[, 4]
  stopifnot(sum(ai) > 0, sum(bi) > 0)
  Ti <- nAi + nBi
  rows <- data.frame(rA = ai / nAi * unit, rB = bi / nBi * unit)
  rows$RR <- ifelse(bi > 0, rows$rA / rows$rB, NA_real_)
  crude <- c(rA = sum(ai) / sum(nAi) * unit, rB = sum(bi) / sum(nBi) * unit)
  dA <- sum(Ti * ai / nAi) / sum(Ti) * unit     # the standard: both groups together
  dB <- sum(Ti * bi / nBi) / sum(Ti) * unit
  E <- sum(nAi * bi / nBi)                      # A's count expected at B's rates
  lim <- poisson_limits(sum(ai), alpha) / E
  R <- sum(ai * nBi / Ti); S <- sum(bi * nAi / Ti)
  V <- sum(nAi * nBi * (ai + bi) / Ti^2)
  MH <- R / S; se <- sqrt(V / (R * S))
  list(unit = unit, alpha = alpha, rows = rows, crude = crude, crude_RR = crude[[1]] / crude[[2]],
       direct_A = dA, direct_B = dB, direct_ratio = dA / dB,
       expected_A = E, SIR = sum(ai) / E, SIR_lo = lim[1], SIR_hi = lim[2],
       MH = MH, MH_lo = MH * exp(-z * se), MH_hi = MH * exp(z * se))
}

# ---------------------------------------------------------------- the examples (made up)
EXAMPLES_TWO <- list("10% of people, 50% of counts" = c(10000, 500, 90000, 500),
                     "Counts in proportion"         = c(10000, 100, 90000, 900),
                     "A county, per 100,000"        = c(150000, 900, 850000, 2100))
EXAMPLE_STAGES_A <- c(500, 400, 120, 280, 180, 40)
EXAMPLE_STAGES_B <- c(500, 350, 70, 210, 140, 20)
EXAMPLE_STRATA <- rbind(c(4000, 160, 18000, 540),
                        c(4000,  60, 36000, 360),
                        c(2000,   6, 36000,  72))
AGE_NAMES <- c("Younger ages", "Middle ages", "Older ages")

# ---------------------------------------------------------------- printing
fmt <- function(x, d = 2) ifelse(is.na(x), "--", formatC(x, format = "f", digits = d, big.mark = ","))
lvl <- function(alpha) sub("\\.?0+$", "", formatC(100 * (1 - alpha), format = "f", digits = 2))

show_two <- function(r) {
  u <- fmt(r$unit, 0); L <- lvl(r$alpha)
  cat(sprintf("\n%-10s%14s%8s%10s%8s%18s%8s\n", "", "People", "Prop.", "Count", "Prop.", paste("Rate per", u), "DI"))
  cat(sprintf("%-10s%14s%8s%10s%8s%18s%8s\n", "Group A", fmt(r$nA, 0), fmt(r$pA, 3), fmt(r$a, 0), fmt(r$cA, 3), fmt(r$rA), fmt(r$DIA)))
  cat(sprintf("%-10s%14s%8s%10s%8s%18s%8s\n", "Group B", fmt(r$nB, 0), fmt(r$pB, 3), fmt(r$b, 0), fmt(r$cB, 3), fmt(r$rB), fmt(r$DIB)))
  cat(sprintf("\nRate ratio A/B        = %s   (%s%% CI %s to %s)\n", fmt(r$RR, 3), L, fmt(r$RR_lo, 3), fmt(r$RR_hi, 3)))
  cat(sprintf("Rate difference A - B = %s per %s   (%s%% CI %s to %s)\n", fmt(r$RD), u, L, fmt(r$RD_lo), fmt(r$RD_hi)))
  cat(sprintf("A's count at B's rate = %s; excess = %s\n", fmt(r$expected_A, 1), fmt(r$excess, 1)))
  cat(sprintf("Excess / all counts (PAF) = %s%%   (Levin's formula: %s%%)\n", fmt(100 * r$PAF, 1), fmt(100 * r$levin, 1)))
  cat(sprintf("Chi-square for proportionality = %s, 1 df, %s\n", fmt(r$chi2, 3),
              if (r$p < 0.0001) "p < 0.0001" else sprintf("p = %.4f", r$p)))
  cat(sprintf("  expected counts if in proportion: A %s, B %s\n", fmt(r$EA, 1), fmt(r$EB, 1)))
  if (r$p < r$alpha) cat("  REJECT H0 because the counts are not in proportion to the populations, and ACCEPT H1.\n")
  else cat("  DO NOT REJECT H0 because there is not enough evidence that the counts are out of\n  proportion to the populations; do not accept H1.\n")
  cat(sprintf("Lorenz curve: (0, 0), (%.3f, %.3f), (1, 1);  Gini = %.3f\n", r$lorenz_x[2], r$lorenz_y[2], r$gini))
  invisible(r)
}

show_stages <- function(s, alpha = 0.05) {
  cat(sprintf("\n%-14s%22s%9s%9s%7s  %s%% CI\n", "Stage", "Rate per", "Rate A", "Rate B", "RRI", lvl(alpha)))
  for (k in seq_len(nrow(s))) {
    ci <- if (is.na(s$lo[k])) "--" else paste0(fmt(s$lo[k]), " to ", fmt(s$hi[k]), if (s$sig[k]) " *" else "")
    cat(sprintf("%-14s%22s%9s%9s%7s  %s\n", s$stage[k], s$per[k], fmt(s$rA[k]), fmt(s$rB[k]), fmt(s$RRI[k]), ci))
  }
  cat("  * the interval does not include 1\n")
  invisible(s)
}

show_adjusted <- function(r, names = AGE_NAMES) {
  L <- lvl(r$alpha)
  cat(sprintf("\n%-14s%12s%12s%8s   (per %s)\n", "", "Rate A", "Rate B", "Ratio", fmt(r$unit, 0)))
  for (k in seq_len(nrow(r$rows)))
    cat(sprintf("%-14s%12s%12s%8s\n", names[k], fmt(r$rows$rA[k]), fmt(r$rows$rB[k]), fmt(r$rows$RR[k], 3)))
  cat(sprintf("%-14s%12s%12s%8s\n", "Crude", fmt(r$crude[[1]]), fmt(r$crude[[2]]), fmt(r$crude_RR, 3)))
  cat(sprintf("%-14s%12s%12s%8s   (standard: both groups together)\n", "Direct", fmt(r$direct_A), fmt(r$direct_B), fmt(r$direct_ratio, 3)))
  cat(sprintf("Indirect: A's count expected at B's rates = %s; SIR = %s (%s%% CI %s to %s)\n",
              fmt(r$expected_A, 1), fmt(r$SIR, 3), L, fmt(r$SIR_lo, 3), fmt(r$SIR_hi, 3)))
  cat(sprintf("Mantel-Haenszel rate ratio = %s (%s%% CI %s to %s)\n", fmt(r$MH, 3), L, fmt(r$MH_lo, 3), fmt(r$MH_hi, 3)))
  invisible(r)
}

# ---------------------------------------------------------------- the menu
disprolab_menu <- function() {
  # from a terminal, the standard input is opened once and read a line at a time
  con <- if (interactive()) NULL else { cc <- file("stdin"); open(cc); cc }
  ask <- function(prompt, default) {
    cat(sprintf("  %s [%s]: ", prompt, format(default, big.mark = ",", scientific = FALSE)))
    s <- if (is.null(con)) readline() else readLines(con, n = 1)
    s <- gsub(",", "", trimws(if (length(s) == 0) "" else s))
    if (s == "") default else as.numeric(s)
  }
  two <- EXAMPLES_TWO[[1]]; unit <- 1000; alpha <- 0.05
  stgA <- c(10000, EXAMPLE_STAGES_A); stgB <- c(90000, EXAMPLE_STAGES_B); strata <- EXAMPLE_STRATA
  repeat {
    cat("\n  1. Two groups   2. Stage by stage (RRI)   3. Adjusted for age   4. Settings   5. Quit\n")
    pick <- ask("Choose", 5)
    if (pick == 1) {
      two <- c(ask("People in Group A", two[1]), ask("Count of Group A", two[2]),
               ask("People in Group B", two[3]), ask("Count of Group B", two[4]))
      if (any(two <= 0) || two[2] > two[1] || two[4] > two[3]) { cat("    Each count must be from 1 to its group's people.\n"); next }
      show_two(two_groups(two[1], two[2], two[3], two[4], unit, alpha))
    } else if (pick == 2) {
      sA <- c(ask("People in Group A", stgA[1]), numeric(6)); sB <- c(ask("People in Group B", stgB[1]), numeric(6))
      ok <- sA[1] >= 1 && sB[1] >= 1
      for (k in 1:6) {
        bA <- sA[STAGE_BASE[k]]; bB <- sB[STAGE_BASE[k]]
        sA[k + 1] <- ask(sprintf("%s of A (0 to A's %s, %s)", STAGE_NAMES[k], STAGE_BASE_NAMES[k], format(bA, big.mark = ",")), min(stgA[k + 1], bA))
        sB[k + 1] <- ask(sprintf("%s of B (0 to B's %s, %s)", STAGE_NAMES[k], STAGE_BASE_NAMES[k], format(bB, big.mark = ",")), min(stgB[k + 1], bB))
        if (sA[k + 1] < 0 || sA[k + 1] > bA || sB[k + 1] < 0 || sB[k + 1] > bB) ok <- FALSE
      }
      if (!ok) { cat("    Each count must be from 0 to the count of the stage that feeds it, so nothing was changed.\n"); next }
      stgA <- sA; stgB <- sB
      show_stages(stages(stgA[1], stgB[1], stgA[2:7], stgB[2:7], alpha), alpha)
    } else if (pick == 3) {
      st <- strata
      for (k in 1:3) {
        st[k, 1] <- ask(sprintf("%s: people of A", AGE_NAMES[k]), st[k, 1])
        st[k, 2] <- ask(sprintf("%s: count of A", AGE_NAMES[k]), min(st[k, 2], st[k, 1]))
        st[k, 3] <- ask(sprintf("%s: people of B", AGE_NAMES[k]), st[k, 3])
        st[k, 4] <- ask(sprintf("%s: count of B", AGE_NAMES[k]), min(st[k, 4], st[k, 3]))
      }
      if (any(st[, c(1, 3)] < 1) || any(st[, 2] < 0 | st[, 2] > st[, 1]) || any(st[, 4] < 0 | st[, 4] > st[, 3]) ||
          sum(st[, 2]) == 0 || sum(st[, 4]) == 0) {
        cat("    Each people must be 1 or more, each count from 0 to its people, and each group needs a count above 0, so nothing was changed.\n"); next
      }
      strata <- st
      show_adjusted(adjusted(strata, unit, alpha))
    } else if (pick == 4) {
      unit <- ask("Rates per (100, 1000, 10000 or 100000)", unit)
      alpha <- ask("Alpha (0.001 to 0.2)", alpha)
    } else break
  }
  invisible(NULL)
}

if (!interactive() && sys.nframe() == 0) {
  cat("DisproLab.R 1.0 (17 Dec 2026), the twin of DisproLab beta ver01\n")
  cat("A teaching aid; not validated for forensic, clinical or legal use.\n")
  disprolab_menu()
}
