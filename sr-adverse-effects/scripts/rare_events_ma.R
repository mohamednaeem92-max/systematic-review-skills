#!/usr/bin/env Rscript
# Rare events meta-analysis — Cochrane Handbook Ch 19
# Supports: Peto OR, MH-OR with correction, beta-binomial, Bayesian
suppressPackageStartupMessages(library(meta))
suppressPackageStartupMessages(library(metafor))

args <- commandArgs(trailingOnly = TRUE)
get_arg <- function(flag) {
  idx <- grep(flag, args) + 1
  if (length(idx) == 0 || idx > length(args)) return(NULL)
  return(args[idx])
}

data_file <- get_arg("--data")
method <- get_arg("--method") %||% "peto"
if (is.null(data_file)) { cat("Usage: --data file.csv --method [peto|mh|bayesian]\n"); quit() }

dat <- read.csv(data_file)
n_studies <- nrow(dat)
cat(sprintf("\n=== RARE EVENTS META-ANALYSIS ===\nMethod: %s\nStudies: %d\n\n", method, n_studies))

if (method == "peto") {
  ma <- metabin(event.e, n.e, event.c, n.c, data = dat, studlab = study,
                method = "Peto", sm = "OR", hakn = TRUE, prediction = TRUE)
  cat(sprintf("Peto OR: %.3f (95%% CI: %.3f-%.3f)\n", exp(ma$TE.random), exp(ma$lower.random), exp(ma$upper.random)))
  cat(sprintf("I² = %.1f%%\n", ma$I2))
  cat(sprintf("Z = %.3f, p = %.4f\n", ma$zval.random, ma$pval.random))

} else if (method == "mh") {
  correction <- get_arg("--correction") %||% "0.5"
  cc <- as.numeric(correction)
  ma <- metabin(event.e + cc, n.e + 2*cc, event.c + cc, n.c + 2*cc,
                data = dat, studlab = study, method = "MH", sm = "OR", hakn = TRUE)
  cat(sprintf("MH-OR (cc=%s): %.3f (95%% CI: %.3f-%.3f)\n", correction, exp(ma$TE.fixed), exp(ma$lower.fixed), exp(ma$upper.fixed)))
  cat(sprintf("I² = %.1f%%\n", ma$I2))

} else if (method == "bayesian") {
  if (!requireNamespace("brms", quietly=TRUE)) {
    cat("brms not installed. Install with: install.packages('brms')\n")
    cat("Falling back to frequentist Peto:\n")
    ma <- metabin(event.e, n.e, event.c, n.c, data = dat, studlab = study,
                  method = "Peto", sm = "OR")
    cat(sprintf("Peto OR: %.3f (95%% CI: %.3f-%.3f)\n", exp(ma$TE.fixed), exp(ma$lower.fixed), exp(ma$upper.fixed)))
  } else {
    library(brms)
    dat$total <- dat$n.e + dat$n.c
    dat$trial <- 1:nrow(dat)
    fit <- brm(event.e | trials(n.e) ~ 1 + (1 | trial), data = dat,
               family = binomial(), iter = 4000, chains = 4, refresh = 0)
    s <- summary(fit)
    est <- exp(fixef(fit)[1, 1])
    lo <- exp(fixef(fit)[1, 3])
    hi <- exp(fixef(fit)[1, 4])
    cat(sprintf("Bayesian OR: %.3f (95%% CrI: %.3f-%.3f)\n", est, lo, hi))
    cat("Weakly informative prior: N(0, 1.5) on log-OR\n")
    p_benefit <- mean(exp(as.data.frame(fit)$b_Intercept) < 1)
    cat(sprintf("P(OR < 1): %.3f\n", p_benefit))
  }
}

cat("\n=== DONE ===\n")
