---
name: revman-project
description: "Manage systematic review projects. Handles listing, creating, opening, deleting, and configuring review projects. Use when the user types `revman list`, `revman new`, `revman open`, `revman rm`, `revman status`, or `revman config`."
allowed-tools: [Read, Write, Edit, Bash, Glob, Grep]
metadata:
  version: 1.0
  domain: systematic-review
---

# RevMan Project Manager

## Context

Reviews are stored as directories under `reviews/<short_name>/` with a `.revman/` subdirectory. The active review is tracked via `.revmanrc` in the workspace root.

Read `references/data-model.md` for the full schema before reading or writing any project files.

---

## Commands

### `revman list`

List all reviews in the `reviews/` directory.

Procedure:
1. Check if `reviews/` exists. If not, inform the user none exist.
2. For each subdirectory, read `.revman/review.json` and extract: `short_name`, `title`, `review_type`, `status`, `included_studies`.
3. Read `.revmanrc` if it exists to identify the active review.
4. Display as a table:

```
 Active  Name                    Type          Status     Included
 ──────  ────                    ────          ──────     ────────
   *    effect-of-x-on-y         intervention  active     12
        another-review           scoping       paused     —
```

### `revman new "<title>" [--type <type>] [--field <field>] [--authors "<name1>,<name2>"]`

Create a new review project.

Procedure:
1. Generate `short_name`: lowercased title with non-alphanumeric replaced by hyphens, collapsed.
2. Check if `reviews/<short_name>/` already exists. If so, error: "Review already exists."
3. Create directory structure:
   ```
   reviews/<short_name>/
   ├── .revman/
   │   ├── review.json
   │   ├── progress.json
   │   ├── pico.json
   │   ├── protocol/
   │   ├── search/
   │   ├── screening/
   │   ├── studies/
   │   ├── rob/
   │   ├── synthesis/
   │   ├── grade/
   │   ├── writing/
   │   └── export/
   └── manuscripts/
   ```
4. Write `review.json` with defaults (title, short_name, type, field, authors, status=active, version=1.0.0, created=now, updated=now).
5. Write `progress.json` with all phases set to `not_started`.
6. Auto-open the review: update `.revmanrc` to set `active_review` to the new short_name.
7. Confirm: "Created review `{title}`. It is now active."

Defaults:

| Flag | Default |
|------|---------|
| `--type` | `intervention` |
| `--field` | `medicine` |
| `--authors` | empty list |

Types allowed: `intervention`, `diagnostic`, `qualitative`, `scoping`, `methodology`

Fields allowed: `medicine`, `cs`, `social-sciences`, `education`, `business`, `engineering`, `humanities`

### `revman open <short_name>`

Set the active review.

Procedure:
1. Check if `reviews/<short_name>/` exists. If not, error.
2. Read the review's `review.json` and display summary.
3. Update `.revmanrc` with `active_review = <short_name>`.
4. Confirm: "Active review set to `{title}`."

### `revman rm <short_name>`

Delete a review project.

Procedure:
1. Confirm with user: "Delete `{title}` and all data? This cannot be undone. Type `yes` to confirm."
2. If confirmed, `rm -rf reviews/<short_name>/`.
3. If this was the active review, clear `.revmanrc` active_review.
4. Confirm deletion.

### `revman status [<short_name>]`

Show the current review's phase completion and key statistics.

Procedure:
1. If `short_name` provided, use it. Otherwise, read `.revmanrc` for active review.
2. If no active review found, error: "No active review. Use `revman list` or `revman open <name>`."
3. Read `review.json` and `progress.json`.
4. Display dashboard:

```
Review: Effect of X on Y  (intervention · medicine)
Status: active  |  Version: 1.0.0  |  Studies: — total / — included

Phase           Status       Outputs
─────           ──────       ───────
PICO            completed    pico-table.md, prospero-readiness-form.md
Protocol        in_progress  —
Search          not_started  —
Screening       not_started  —
Extraction      not_started  —
Risk of Bias    not_started  —
Synthesis       not_started  —
GRADE           not_started  —
Writing         not_started  —
Update          not_started  —
```

### `revman config [key] [value]`

Set or view review metadata.

Procedure:
1. Read `.revmanrc` for active review. Error if none.
2. If no arguments, display all metadata from `review.json`.
3. If key and value provided, update `review.json`:
   - Allowed keys: `title`, `authors`, `field`, `registration`, `status`
   - `authors` is comma-separated → convert to array
   - Reject unknown keys with error.
   - Update `updated` timestamp.
   - Confirm: "Set `{key}` = `{value}`."

---

## Error Handling

| Situation | Response |
|-----------|----------|
| `reviews/` dir missing on list | "No reviews found. Create one with `revman new`." |
| No active review on status/config | "No active review. Use `revman list` or `revman open <name>`." |
| Review not found on open/rm | "Review `{name}` not found. Use `revman list` to see available reviews." |
| Duplicate name on new | "Review `{name}` already exists." |
| Invalid review type | "Invalid type `{x}`. Allowed: intervention, diagnostic, qualitative, scoping, methodology." |
| Invalid field | "Invalid field `{x}`. See data model for allowed values." |
| Unknown config key | "Unknown key `{x}`. Allowed: title, authors, field, registration, status." |
