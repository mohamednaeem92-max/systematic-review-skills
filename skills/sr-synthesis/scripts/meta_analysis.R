#!/usr/bin/env python3
# -*- mode: R -*-
#
# meta_analysis.R — Complete meta-analysis pipeline for systematic reviews
#
# Usage: Rscript meta_analysis.R --data <file.csv> --outcome "<name>"
#        [--effect RR|OR|MD|SMD|HR] [--model random|fixed]
#
# CSV columns for dichotomous: study,event_t,n_t,event_c,n_c
# CSV columns for continuous: study,mean_t,sd_t,n_t,mean_c,sd_c,n_c

suppressPackageStartupMessages({
  library(meta)
  library(metafor)
})

parse_args <- function() {
  args <- commandArgs(trailingOnly = TRUE)
  get_val <- function(flag) {
    idx <- grep(flag, args) + 1
    if (length(idx) == 0 || idx > length(args)) return(NULL)
    return(args[idx])
  }
  list(
    data_file = get_val("--data"),
    outcome = get_val("--outcome") %||% "Outcome",
    effect = get_val("--effect") %||% "RR",
    model = get_val("--model") %||% "random"
  )
}

`%||%` <- function(a, b) if (is.null(a)) b else a

dat <- read.csv(opt$data_file, stringsAsFactors = FALSE)
opt <- parse_args()

cat("\n========================================\n")
cat("  META-ANALYSIS RESULTS\n")
cat("  Outcome:", opt$outcome, "\n")
cat("  Effect:", opt$effect, "| Model:", ifelse(opt$model == "random", "Random-effects (REML)", "Fixed-effect"), "\n")
cat("========================================\n\n")

is_dichotomous <- all(c("event_t", "n_t", "event_c", "n_c") %in% names(dat))

if (is_dichotomous) {
  sm <- switch(opt$effect, RR = "RR", OR = "OR", RD = "RD", "RR")
  ma <- metabin(
    event.e = event_t, n.e = n_t,
    event.c = event_c, n.c = n_c,
    studlab = study, data = dat,
    method = ifelse(opt$model == "fixed", "MH", "REML"),
    sm = sm, hakn = TRUE, prediction = TRUE,
    overall = TRUE, random = TRUE, fixed = TRUE
  )
} else {
  sm <- switch(opt$effect, MD = "MD", SMD = "SMD", "MD")
  ma <- metacont(
    n.e = n_t, mean.e = mean_t, sd.e = sd_t,
    n.c = n_c, mean.c = mean_c, sd.c = sd_c,
    studlab = study, data = dat,
    method = ifelse(opt$model == "fixed", "MH", "REML"),
    sm = sm, hakn = TRUE, prediction = TRUE,
    overall = TRUE, random = TRUE, fixed = TRUE
  )
}

cat("Studies:", length(ma$studlab), "\n")
cat("Total participants:", sum(ma$n.e) + sum(ma$n.c), "\n\n")

# Random-effects results
if (opt$model == "random") {
  est <- exp(ma$TE.random)
  lo <- exp(ma$lower.random)
  hi <- exp(ma$upper.random)
  plo <- exp(ma$lower.predict)
  phi <- exp(ma$upper.predict)
  cat(sprintf("Pooled %s: %.3f (95%% CI: %.3f-%.3f)\n", sm, est, lo, hi))
  cat(sprintf("95%% Prediction Interval: %.3f-%.3f\n", plo, phi))
  cat(sprintf("z = %.3f, p = %.4f\n\n", ma$zval.random, ma$pval.random))
} else {
  cat(sprintf("Pooled %s: %.3f (95%% CI: %.3f-%.3f)\n\n", sm, exp(ma$TE.fixed), exp(ma$lower.fixed), exp(ma$upper.fixed)))
}

cat("--- HETEROGENEITY ---\n")
cat(sprintf("I² = %.1f%% (95%% CI: %.1f%%-%.1f%%)\n", ma$I2, ma$lower.I2, ma$upper.I2))
cat(sprintf("τ² = %.4f\n", ma$tau2))
cat(sprintf("Q = %.2f (df = %d, p = %.4f)\n\n", ma$Q, ma$df.Q, ma$pval.Q))

cat("--- INDIVIDUAL STUDIES ---\n")
for (i in seq_len(nrow(dat))) {
  cat(sprintf("  %s: %.2f (%.2f-%.2f), weight = %.1f%%\n",
      ma$studlab[i], exp(ma$TE[i]), exp(ma$lower[i]), exp(ma$upper[i]), ma$w.random[i]))
}

# Forest plot
outname <- gsub("[^A-Za-z0-9]", "_", opt$outcome)
png(paste0("forest_", outname, ".png"), width = 900, height = 400 + 35 * nrow(dat))
forest(ma, leftlabs = c("Study", "Events", "Total", "Events", "Total"),
       rightlabs = c(sm, "95% CI", "Weight"),
       smlab = opt$outcome, colgap = unit(4, "mm"),
       fontsize = 10, print.tau2 = TRUE, print.I2 = TRUE, print.Q = TRUE)
dev.off()
cat("\n✓ Forest plot saved: forest_", outname, ".png\n", sep = "")

# Funnel plot and Egger's test (only if >= 10 studies)
n_studies <- length(ma$studlab)
if (n_studies >= 10) {
  png(paste0("funnel_", outname, ".png"), width = 700, height = 600)
  funnel(ma, studlab = TRUE, xlab = sm)
  dev.off()
  cat("✓ Funnel plot saved: funnel_", outname, ".png\n", sep = "")

  egger <- metabias(ma, method = "Egger")
  cat(sprintf("\n--- PUBLICATION BIAS ---\n"))
  cat(sprintf("Egger's test: t = %.3f, p = %.4f\n", egger$statistic, egger$p.value))

  if (egger$p.value < 0.10) {
    cat("Asymmetry detected (p < 0.10). Running trim-and-fill...\n")
    rma_obj <- rma(yi = ma$TE, sei = ma$seTE, method = "REML")
    tf <- trimfill(rma_obj)
    cat(sprintf("Trim-and-fill adjusted estimate: %.3f (95%% CI: %.3f-%.3f)\n",
        exp(tf$beta), exp(tf$ci.lb), exp(tf$ci.ub)))
    cat(sprintf("Studies imputed: %d\n\n", tf$k0))
  } else {
    cat("No significant asymmetry detected.\n\n")
  }
} else {
  cat("\nNote: <10 studies — publication bias not formally assessed.\n")
}

# Leave-one-out sensitivity
cat("\n--- LEAVE-ONE-OUT ANALYSIS ---\n")
for (i in seq_len(nrow(dat))) {
  ma_loo <- update(ma, subset = -i)
  cat(sprintf("  Without %s: %.3f (%.3f-%.3f), I² = %.1f%%\n",
      ma$studlab[i], exp(ma_loo$TE.random), exp(ma_loo$lower.random),
      exp(ma_loo$upper.random), ma_loo$I2))
}

cat("\n========================================\n")
cat("  ANALYSIS COMPLETE\n")
cat("========================================\n")
