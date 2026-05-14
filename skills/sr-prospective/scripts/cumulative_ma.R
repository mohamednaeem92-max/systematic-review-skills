#!/usr/bin/env Rscript
# Cumulative meta-analysis — Cochrane Handbook Ch 22
suppressPackageStartupMessages(library(meta))

args <- commandArgs(trailingOnly = TRUE)
get_arg <- function(flag) {
  idx <- grep(flag, args) + 1
  if (length(idx) == 0 || idx > length(args)) return(NULL)
  return(args[idx])
}

data_file <- get_arg("--data")
date_col <- get_arg("--date-column") %||% "year"
if (is.null(data_file)) { cat("Usage: --data ma.csv --date-column year\n"); quit() }

dat <- read.csv(data_file)
if (!date_col %in% names(dat)) {
  cat(sprintf("Date column '%s' not found.\n", date_col))
  quit()
}

dat <- dat[order(dat[[date_col]]), ]
cat("\n=== CUMULATIVE META-ANALYSIS ===\n")
cat(sprintf("Studies ordered by: %s\n\n", date_col))

# Run cumulative meta-analysis
ma_cum <- metacum(metabin(event.e, n.e, event.c, n.c, data=dat, studlab=study,
                           method="REML", sm="RR"))

for (i in 1:nrow(dat)) {
  ma_i <- ma_cum[i,]
  cat(sprintf("After %s (%d): RR = %.3f (%.3f-%.3f), I² = %.1f%%\n",
      dat$study[i], dat[[date_col]][i],
      exp(ma_i$TE), exp(ma_i$lower), exp(ma_i$upper),
      ifelse(is.null(ma_i$I2), 0, ma_i$I2)))
}

cat("\n--- Interpretation ---\n")
# Check: did the estimate stabilize?
changes <- c()
for (i in 2:nrow(dat)) {
  change <- abs(exp(ma_cum[i,]$TE) - exp(ma_cum[i-1,]$TE)) / exp(ma_cum[i-1,]$TE) * 100
  changes <- c(changes, change)
}
if (length(changes) >= 2) {
  last_change <- changes[length(changes)]
  if (last_change < 5) {
    cat(sprintf("The estimate has stabilized. Last addition changed the pooled estimate by %.1f%%.\n", last_change))
  } else {
    cat(sprintf("The estimate may not yet be stable. Last addition changed it by %.1f%%.\n", last_change))
  }
}

cat("\n=== DONE ===\n")
