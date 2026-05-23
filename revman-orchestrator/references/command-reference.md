# RevMan CLI Reference

## Usage

```
revman [command] [args...]
```

## Commands

### General
| Command | Description |
|---------|-------------|
| `revman` | Show active review dashboard |
| `revman help` | Show this reference |

### Project Management
| Command | Description |
|---------|-------------|
| `revman list` | List all reviews |
| `revman new "<title>" [flags]` | Create a new review |
| `revman open <short_name>` | Set active review |
| `revman rm <short_name>` | Delete a review (requires confirmation) |
| `revman status [short_name]` | Show phase completion dashboard |
| `revman config [key] [value]` | View or set review metadata |

### `revman new` Flags
| Flag | Default | Values |
|------|---------|--------|
| `--type` | `intervention` | intervention, diagnostic, qualitative, scoping, methodology |
| `--field` | `medicine` | medicine, cs, social-sciences, education, business, engineering, humanities |
| `--authors` | `""` | Comma-separated names |

### `revman config` Keys
title, authors, field, registration, status

### Phase Commands
| Command | Routes to | Phase |
|---------|-----------|-------|
| `revman pico` | sr-pico | 1 |
| `revman protocol` | sr-protocol | 2 |
| `revman search` | sr-search | 3 |
| `revman screen` | sr-screening | 4 |
| `revman extract` | sr-extraction | 5 |
| `revman rob` | sr-rob | 6 |
| `revman synthesis` | sr-synthesis | 7 |
| `revman grade` | sr-grade | 8 |
| `revman write` | sr-writing | 9 |
| `revman update` | sr-update | 10 |

### Study Management & Utilities
| Command | Routes to | Status |
|---------|-----------|--------|
| `revman studio` | revman-studio | ✅ Live |
| `revman studio add` | revman-studio | Add a study |
| `revman studio show <id>` | revman-studio | View study details |
| `revman studio edit <id>` | revman-studio | Edit study fields |
| `revman studio rm <id>` | revman-studio | Remove a study |
| `revman calc` | revman-calculator | ✅ Live |
| `revman calc sd` | revman-calculator | Impute SD from SE/CI/IQR/range |
| `revman calc contrast` | revman-calculator | Calculate OR/RR/RD/MD/SMD |
| `revman calc combine` | revman-calculator | Combine study arms |
| `revman forest [--outcome <id>]` | revman-forest | ✅ Generate forest plot |
| `revman forest --manual` | revman-forest | Enter studies manually |
| `revman funnel [--outcome <id>]` | revman-funnel | ✅ Generate funnel plot |
| `revman funnel --manual` | revman-funnel | Enter studies manually |
| `revman prisma` | revman-prisma | ✅ Generate PRISMA flow diagram |
| `revman export` | revman-export | ✅ Export menu |
| `revman export manuscript` | revman-export | Generate full manuscript |
| `revman export data` | revman-export | Generate data package (CSV) |
| `revman export prisma` | revman-export | Generate PRISMA 2020 checklist |
| `revman export study-table` | revman-export | Generate study characteristics table |
| `revman export archive` | revman-export | Generate .tar.gz archive |
| `revman export all` | revman-export | Run all exports |
