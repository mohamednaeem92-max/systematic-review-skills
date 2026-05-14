#!/usr/bin/env Rscript
# Trial Sequential Analysis — Cochrane Handbook Ch 22
suppressPackageStartupMessages(library(meta))

args <- commandArgs(trailingOnly = TRUE)
get_arg <- function(flag) {
  idx <- grep(flag, args) + 1
  if (length(idx) == 0 || idx > length(args)) return(NULL)
  return(args[idx])
}

data_file <- get_arg("--data")
if (is.null(data_file)) { cat("Usage: --data ma.csv [--event-rate 0.10] [--rrr 0.25]\n"); quit() }

dat <- read.csv(data_file)
event_rate <- as.numeric(get_arg("--event-rate") %||% "0.10")
rrr <- as.numeric(get_arg("--rrr") %||% "0.25")
alpha <- as.numeric(get_arg("--alpha") %||% "0.05")
power <- as.numeric(get_arg("--power") %||% "0.80")

# Compute current sample size and events
total_n <- sum(dat$n.e) + sum(dat$n.c)
total_events <- sum(dat$event.e) + sum(dat$event.c)

# Required Information Size (RIS) for a single trial
z_alpha <- qnorm(1 - alpha/2)
z_beta <- qnorm(power)
ris <- ceiling(4 * (z_alpha + z_beta)^2 * event_rate * (1 - event_rate) / (event_rate * rrr)^2)

# Cumulative Z-statistic
ma <- metabin(event.e, n.e, event.c, n.c, data = dat, studlab = study,
              method = "REML", sm = "RR", hakn = TRUE)
z_current <- ma$zval.random

# Monitoring boundary (O'Brien-Fleming, 5 looks)
n_looks <- min(5, nrow(dat))
obf_boundary <- z_alpha / sqrt(1:n_looks)

cat("\n=== TRIAL SEQUENTIAL ANALYSIS ===\n")
cat(sprintf("Event rate (control): %.1f%%\n", event_rate * 100))
cat(sprintf("Relative risk reduction: %.1f%%\n", rrr * 100))
cat(sprintf("Alpha: %.2f, Power: %.0f%%\n", alpha, power * 100))
cat(sprintf("Required Information Size: %d\n\n", ris))

cat(sprintf("Current total N: %d (%.1f%% of RIS)\n", total_n, total_n/ris*100))
cat(sprintf("Current total events: %d\n", total_events))
cat(sprintf("Current Z-value: %.3f (p = %.4f)\n\n", z_current, ma$pval.random))

cat("O'Brien-Fleming monitoring boundaries:\n")
for (i in 1:min(n_looks, nrow(dat))) {
  cat(sprintf("  Look %d (after study %d): ±%.3f\n", i, ceiling(nrow(dat)*i/n_looks), obf_boundary[i]))
}

# Is the current Z beyond the boundary?
current_look <- min(n_looks, nrow(dat))
final_boundary <- obf_boundary[min(length(obf_boundary), current_look)]
if (abs(z_current) > final_boundary) {
  cat(sprintf("\nRESULT: Z-curve (%.3f) CROSSES the monitoring boundary (%.3f)\n", z_current, final_boundary))
  cat("CONCLUSION: Sufficient evidence accumulated. Further trials unlikely to change conclusion.\n")
} else {
  cat(sprintf("\nRESULT: Z-curve (%.3f) within monitoring boundary (%.3f)\n", z_current, final_boundary))
  cat(sprintf("CONCLUSION: Evidence inconclusive. Need %.0f%% more participants to reach RIS.\n",
              (ris - total_n) / ris * 100))
}

# Futility assessment
required_z_at_current_n <- z_alpha * sqrt(total_n / ris)
if (abs(z_current) < required_z_at_current_n) {
  cat("Futility: Not crossed. Continued research may still detect the expected effect.\n")
} else {
  cat("Futility: Crossed. The expected effect is unlikely to be detected even with more data.\n")
}
cat("\n=== DONE ===\n")
