#!/usr/bin/env Rscript
# Heterogeneity interpreter: takes I2, tau2, Q stats and generates narrative text

library(optparse)

parser <- OptionParser(description = "Generate heterogeneity interpretation narrative")
parser <- add_option(parser, "--i2", type="double", help="I-squared value (percentage)")
parser <- add_option(parser, "--i2-low", type="double", default=NA, help="Lower bound of I2 95% CI")
parser <- add_option(parser, "--i2-high", type="double", default=NA, help="Upper bound of I2 95% CI")
parser <- add_option(parser, "--tau2", type="double", default=NA, help="Tau-squared value")
parser <- add_option(parser, "--q", type="double", default=NA, help="Cochran's Q statistic")
parser <- add_option(parser, "--q-df", type="integer", default=NA, help="Degrees of freedom for Q")
parser <- add_option(parser, "--q-p", type="double", default=NA, help="P-value for Q")
parser <- add_option(parser, "--pi-lower", type="double", default=NA, help="95% prediction interval lower bound")
parser <- add_option(parser, "--pi-upper", type="double", default=NA, help="95% prediction interval upper bound")
parser <- add_option(parser, "--effect-measure", type="character", default="RR", help="Effect measure (RR, OR, MD, SMD)")
parser <- add_option(parser, "--effect-estimate", type="double", default=NA, help="Pooled effect estimate")

args <- parse_args(parser)

if (is.na(args$i2)) {
  stop("--i2 is required")
}

i2 <- args$i2

# Categorize heterogeneity
category <- ifelse(i2 < 25, "low",
            ifelse(i2 < 50, "moderate",
            ifelse(i2 < 75, "substantial", "considerable")))

cat_text <- switch(category,
  low = "Low heterogeneity \u2014 studies show consistent effects",
  moderate = "Moderate heterogeneity \u2014 explore with pre-specified subgroup analyses",
  substantial = "Substantial heterogeneity \u2014 pooled estimate should be interpreted cautiously",
  considerable = "Considerable heterogeneity \u2014 meta-analysis may be misleading"
)

cat("\n=== HETEROGENEITY INTERPRETATION ===\n\n")

# I2 line
ci_part <- ""
if (!is.na(args$i2_low) && !is.na(args$i2_high)) {
  ci_part <- sprintf(" (95%% CI: %.1f%%-%.1f%%)", args$i2_low, args$i2_high)
}
cat(sprintf("Heterogeneity: I\u00B2 = %.1f%%%s\n", i2, ci_part))
cat(sprintf("  \u2514\u2500\u2500 %s\n\n", cat_text))

# Additional metrics
if (!is.na(args$tau2)) {
  cat(sprintf("Tau\u00B2 = %.4f\n", args$tau2))
}
if (!is.na(args$q) && !is.na(args$q_df) && !is.na(args$q_p)) {
  cat(sprintf("Cochran's Q = %.2f (df = %d, p = %.4f)\n", args$q, args$q_df, args$q_p))
}
cat("\n")

# Narrative generation
narrative <- sprintf("There was %s heterogeneity among studies (I\u00B2 = %.1f%%", category, i2)
if (!is.na(args$tau2)) {
  narrative <- paste0(narrative, sprintf(", \u03C4\u00B2 = %.4f", args$tau2))
}
if (!is.na(args$q) && !is.na(args$q_p)) {
  narrative <- paste0(narrative, sprintf(", Q = %.2f, p = %.4f", args$q, args$q_p))
}
narrative <- paste0(narrative, ").")

cat("Narrative:\n")
cat(narrative)
cat("\n\n")

# Prediction interval interpretation
if (!is.na(args$pi_lower) && !is.na(args$pi_upper)) {
  cat(sprintf("The 95%% prediction interval ranged from %.3f to %.3f.\n", args$pi_lower, args$pi_upper))
  crosses_null <- (args$pi_lower < 1 && args$pi_upper > 1)
  if (crosses_null && category != "low") {
    cat("This suggests the true effect in a new clinical setting could be null or in the opposite direction.")
  } else if (!crosses_null) {
    cat("This suggests the true effect direction is consistent across settings.")
  } else {
    cat("This provides context for the expected range of true effects.")
  }
  cat("\n\n")
}

# Recommendation
if (i2 > 75) {
  cat("Recommendation: Do NOT report pooled estimate as primary. Investigate outlier studies, measurement differences, and population differences. Consider narrative synthesis.\n")
} else if (i2 > 50) {
  cat("Recommendation: Identify potential sources of clinical/methodological heterogeneity. Consider subgroup analyses or meta-regression.\n")
} else {
  cat("Recommendation: Heterogeneity is acceptable for pooling. Proceed with reporting the pooled estimate.\n")
}

cat("\n=== DONE ===\n")
