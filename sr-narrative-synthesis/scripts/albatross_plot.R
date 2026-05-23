#!/usr/bin/env Rscript
# Albatross plot: scatter of sample size vs P value, with effect size contours
# Method: Harrison et al. 2017, BMJ Evidence-Based Medicine

suppressPackageStartupMessages(library(optparse))
suppressPackageStartupMessages(library(ggplot2))

parser <- OptionParser(description = "Generate albatross plot (sample size vs P value with effect contours)")
parser <- add_option(parser, "--data", help="CSV with columns: study, n, p_value, direction")
parser <- add_option(parser, "--output", default="albatross_plot.png", help="Output PNG file")
args <- parse_args(parser)

if (is.null(args$data)) {
  stop("--data is required. CSV must have columns: study, n, p_value, direction")
}

dat <- read.csv(args$data, stringsAsFactors = FALSE)

# Ensure required columns
if (!all(c("n", "p_value", "direction") %in% names(dat))) {
  stop("CSV must contain columns: n, p_value, direction (and optionally study)")
}

dat$direction <- ifelse(dat$direction == "+", "Favours intervention", "Favours control")
dat$log_n <- log10(dat$n)
dat$neg_log_p <- -log10(dat$p_value)

# Generate contour lines for different effect sizes (Cohen's d approximation)
# Using the formula: t = d * sqrt(n), p from t distribution
contours <- expand.grid(
  n = seq(10, max(dat$n) * 1.2, length.out = 100),
  d = c(0.2, 0.5, 0.8)
)
contours$p_value <- 2 * pt(-abs(contours$d) * sqrt(contours$n), df = contours$n - 2)
contours$neg_log_p <- -log10(contours$p_value)
contours$d_label <- paste0("d = ", contours$d)

p <- ggplot(dat, aes(x = log_n, y = neg_log_p)) +
  geom_line(data = contours, aes(group = d_label, linetype = d_label),
            color = "grey50", alpha = 0.6) +
  geom_point(aes(color = direction), size = 3, alpha = 0.7) +
  scale_linetype_manual(values = c("dashed", "dotdash", "dotted"),
                        name = "Effect size") +
  scale_color_manual(values = c("Favours intervention" = "#2E86AB",
                                 "Favours control" = "#A23B72")) +
  labs(
    x = expression(log[10]("Sample size")),
    y = expression(-log[10]("P value")),
    title = "Albatross Plot",
    subtitle = "Contours show approximated effect sizes (Cohen's d)"
  ) +
  theme_minimal(base_size = 12) +
  theme(
    legend.position = "bottom",
    plot.title = element_text(face = "bold")
  )

ggsave(args$output, p, width = 8, height = 6, dpi = 300)
cat("Albatross plot saved to:", args$output, "\n")
