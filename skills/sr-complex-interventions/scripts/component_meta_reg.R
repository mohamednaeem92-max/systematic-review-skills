#!/usr/bin/env Rscript
# Meta-regression by intervention component presence/absence
suppressPackageStartupMessages(library(meta))
suppressPackageStartupMessages(library(metafor))

args <- commandArgs(trailingOnly = TRUE)
get_arg <- function(flag) {
  idx <- grep(flag, args) + 1
  if (length(idx) == 0 || idx > length(args)) return(NULL)
  return(args[idx])
}

data_file <- get_arg("--data")
components_str <- get_arg("--components")
outcome_var <- get_arg("--outcome") %||% "outcome"

if (is.null(data_file) || is.null(components_str)) {
  cat("Usage: Rscript component_meta_reg.R --data file.csv --components comp1,comp2 --outcome outcome\n")
  quit()
}

dat <- read.csv(data_file)
components <- strsplit(components_str, ",")[[1]]

for (comp in components) {
  if (!comp %in% names(dat)) {
    cat(sprintf("Component '%s' not found in data. Available: %s\n", comp, paste(names(dat), collapse=", ")))
    quit()
  }
}

# Run meta-regression per component
cat("\n=== COMPONENT META-REGRESSION ===\n")
cat(sprintf("Outcome: %s\n", get_arg("--outcome")))
cat(sprintf("Components: %s\n\n", paste(components, collapse=", ")))

if (!all(c("TE", "seTE") %in% names(dat))) {
  # Assuming data has event counts — do meta-analysis per component
  for (comp in components) {
    cat(sprintf("\n--- Component: %s ---\n", comp))
    sub <- dat[dat[[comp]] == 1, ]
    cat(sprintf("  Studies WITH component: %d\n", nrow(sub)))
    
    ma_with <- try(metabin(event.e, n.e, event.c, n.c, data=sub, studlab=study,
                           method="REML", sm="RR", hakn=TRUE), silent=TRUE)
    if (!inherits(ma_with, "try-error")) {
      cat(sprintf("  Pooled RR (with): %.3f (%.3f-%.3f), I²=%.1f%%\n",
          exp(ma_with$TE.random), exp(ma_with$lower.random), exp(ma_with$upper.random), ma_with$I2))
    }
    
    sub_no <- dat[dat[[comp]] == 0, ]
    cat(sprintf("  Studies WITHOUT component: %d\n", nrow(sub_no)))
    if (nrow(sub_no) >= 2) {
      ma_without <- try(metabin(event.e, n.e, event.c, n.c, data=sub_no, studlab=study,
                                method="REML", sm="RR", hakn=TRUE), silent=TRUE)
      if (!inherits(ma_without, "try-error")) {
        cat(sprintf("  Pooled RR (without): %.3f (%.3f-%.3f), I²=%.1f%%\n",
            exp(ma_without$TE.random), exp(ma_without$lower.random), exp(ma_without$upper.random), ma_without$I2))
      }
    }
  }
}

cat("\n=== DONE ===\n")
