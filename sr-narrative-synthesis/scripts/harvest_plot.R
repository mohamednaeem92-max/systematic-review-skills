#!/usr/bin/env Rscript
# Harvest plot: bars grouped by effect direction, height weighted by sample size
# Method: Ogilvie et al. 2008, Journal of Epidemiology & Community Health

suppressPackageStartupMessages(library(optparse))
suppressPackageStartupMessages(library(ggplot2))

parser <- OptionParser(description = "Generate harvest plot: bars by effect direction, height by sample size")
parser <- add_option(parser, "--data", help="CSV with columns: study, n, direction, quality, label")
parser <- add_option(parser, "--output", default="harvest_plot.png", help="Output PNG file")
args <- parse_args(parser)

if (is.null(args$data)) {
  stop("--data is required. CSV must have columns: study, n, direction")
}

dat <- read.csv(args$data, stringsAsFactors = FALSE)
if (!all(c("n", "direction") %in% names(dat))) {
  stop("CSV must contain columns: n, direction (and optionally study, quality, label)")
}

# Normalize bar heights relative to max n
dat$height <- dat$n / max(dat$n, na.rm = TRUE) * 100
dat$direction <- ifelse(dat$direction == "+", "Favours intervention",
                 ifelse(dat$direction == "-", "Favours control", "No effect"))
dat$direction <- factor(dat$direction, levels = c("Favours control", "No effect", "Favours intervention"))

# Add label or study ID
if (!"label" %in% names(dat)) {
  dat$label <- if ("study" %in% names(dat)) dat$study else paste0("Study ", seq_len(nrow(dat)))
}

# Add quality annotation if available
dat$quality_label <- ""
if ("quality" %in% names(dat)) {
  dat$quality_label <- paste0("RoB: ", dat$quality)
}

p <- ggplot(dat, aes(x = reorder(label, direction), y = height, fill = direction)) +
  geom_bar(stat = "identity", width = 0.7, color = "black", size = 0.3) +
  geom_text(aes(label = paste0("n=", n)), y = 2, hjust = 0, size = 3, color = "white") +
  coord_flip() +
  scale_fill_manual(values = c("Favours control" = "#D55E00",
                                "No effect" = "#999999",
                                "Favours intervention" = "#0072B2")) +
  labs(
    x = "Study",
    y = "Relative weight (% of max sample size)",
    fill = "Direction of effect",
    title = "Harvest Plot",
    subtitle = "Bar height proportional to sample size"
  ) +
  theme_minimal(base_size = 12) +
  theme(
    legend.position = "bottom",
    plot.title = element_text(face = "bold"),
    panel.grid.major.y = element_blank()
  ) +
  ylim(0, max(dat$height) * 1.15)

ggsave(args$output, p, width = 8, height = max(4, nrow(dat) * 0.4), dpi = 300)
cat("Harvest plot saved to:", args$output, "\n")
