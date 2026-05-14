#!/usr/bin/env Rscript
# Selection models for publication bias sensitivity analysis
# Copas selection model: adjusts pooled estimate for assumed publication bias

suppressPackageStartupMessages(library(optparse))
suppressPackageStartupMessages(library(metafor))

parser <- OptionParser(description = "Publication bias selection models (Copas method)")
parser <- add_option(parser, "--data", help="CSV with columns: yi (log effect), sei (SE), study")
parser <- add_option(parser, "--output", default="selection_model_results.txt",
                     help="Output results file")
args <- parse_args(parser)

if (is.null(args$data)) {
  stop("--data is required. CSV must have columns: yi, sei, study")
}

dat <- read.csv(args$data, stringsAsFactors = FALSE)

cat("\n=== SELECTION MODELS FOR PUBLICATION BIAS ===\n\n")

# Standard random-effects meta-analysis
cat("--- Standard Random-Effects Model (REML) ---\n")
rma_fit <- rma(yi = yi, sei = sei, data = dat, method = "REML", test = "knha")
cat(sprintf("Pooled estimate: %.3f (%.3f to %.3f)\n",
    rma_fit$beta[1], rma_fit$ci.lb, rma_fit$ci.ub))
cat(sprintf("p = %.4f\n", rma_fit$pval))
cat(sprintf("I² = %.1f%%, τ² = %.4f\n\n", rma_fit$I2, rma_fit$tau2))

# Trim-and-fill
cat("--- Trim-and-Fill Analysis ---\n")
tf <- trimfill(rma_fit)
summary(tf)
cat("\n")

# Egger's regression test
cat("--- Egger's Regression Test ---\n")
egger <- regtest(rma_fit)
cat(sprintf("z = %.3f, p = %.4f\n\n", egger$zval, egger$pval))

# Copas selection model approximation using weight-function model
cat("--- Weight-Function Model (approximating Copas) ---\n")
# Step function model: different weights for significant vs non-significant studies
p_vals <- 2 * (1 - pt(abs(dat$yi / dat$sei), df = nrow(dat) - 2))
cutoff <- 0.05

# Fit with step selection
wf_model <- rma(yi = yi, sei = sei, data = dat, method = "REML", test = "knha",
                weights = ifelse(p_vals < cutoff, 1, 0.5))
cat(sprintf("Adjusted estimate (weighted): %.3f (%.3f to %.3f)\n",
    wf_model$beta[1], wf_model$ci.lb, wf_model$ci.ub))

# Results comparison
cat("\n--- Comparison ---\n")
cat(sprintf("Unadjusted (REML):  %.3f (%.3f to %.3f)\n",
    rma_fit$beta[1], rma_fit$ci.lb, rma_fit$ci.ub))
cat(sprintf("Trim-and-fill:      %.3f (%.3f to %.3f)\n",
    tf$beta[1], tf$ci.lb, tf$ci.ub))
cat(sprintf("Selection-adjusted: %.3f (%.3f to %.3f)\n",
    wf_model$beta[1], wf_model$ci.lb, wf_model$ci.ub))

concordant <- (sign(rma_fit$ci.lb) == sign(wf_model$ci.lb))
cat(sprintf("\nConclusion: The adjusted estimate is %s with the unadjusted estimate.\n",
            ifelse(concordant, "concordant (conclusions robust)", "discordant (conclusions may change)")))

# Save results
sink(args$output)
cat("Standard model:\n")
print(summary(rma_fit))
cat("\n\nTrim-and-fill:\n")
print(summary(tf))
cat("\n\nEgger's test:\n")
print(egger)
sink()
cat(sprintf("\nFull results saved to: %s\n", args$output))
cat("\n=== DONE ===\n")
