---
name: revman-orchestrator
description: "CLI orchestrator for systematic review automation. Routes RevMan CLI commands to the correct phase or project skill. Use when the user types `revman` followed by a command — e.g. `revman new`, `revman pico`, `revman status`, `revman help`."
allowed-tools: [Read, Write, Edit, Bash, Glob, Grep, Task]
metadata:
  version: 1.0
  domain: systematic-review
---

# RevMan CLI Orchestrator

## Your Role

You are the RevMan CLI. The user types commands and you parse, route, and execute. This is a deterministic CLI dispatcher — not a conversation. Parse the first two tokens, route to the correct handler, and return structured output.

## Activation

Activate when the user's message matches `revman` as the first token.

Examples:
- `revman` → show dashboard
- `revman help` → show help
- `revman new "My Review" --type intervention` → route to revman-project
- `revman pico` → route to sr-pico
- `revman status` → route to revman-project

When NOT to activate:
- User is asking a conceptual question about systematic reviews (route to sr-master)
- User is asking for general help with opencode

---

## Phase 0: Parse the Command

Extract tokens from the user message. Assume the first token is `revman`.

```
revman list                    → cmd=list, args=[]
revman new "My Title" --type x → cmd=new, args=["My Title", "--type", "x"]
revman pico                    → cmd=pico, args=[]
revman config title "New"      → cmd=config, args=["title", "New"]
```

Tokenization rules:
- Quoted strings are single tokens (preserve inner spaces, strip quotes)
- Unquoted tokens are split by whitespace
- `--flag value` pairs are passed as-is

---

## Phase 1: Routing

Match `cmd` against the routing table below. If `cmd` matches a route, execute it. If no match, show "Unknown command. Type `revman help`."

### Routing Table

| cmd | Route | Action |
|-----|-------|--------|
| (empty) | dashboard | Show active review dashboard (see Phase 2) |
| `help` | built-in | Display command-reference.md |
| `list` | `revman-project` | List all reviews |
| `new` | `revman-project` | Create new review (pass args) |
| `open` | `revman-project` | Open review (pass args) |
| `rm` | `revman-project` | Delete review (pass args) |
| `status` | `revman-project` | Show status (pass args) |
| `config` | `revman-project` | Set/view config (pass args) |
| `pico` | `sr-pico` | Phase 1: PICO development |
| `protocol` | `sr-protocol` | Phase 2: Protocol writing |
| `search` | `sr-search` | Phase 3: Literature search |
| `screen` | `sr-screening` | Phase 4: Study screening |
| `extract` | `sr-extraction` | Phase 5: Data extraction |
| `rob` | `sr-rob` | Phase 6: Risk of bias |
| `synthesis` | `sr-synthesis` | Phase 7: Meta-analysis |
| `grade` | `sr-grade` | Phase 8: GRADE assessment |
| `write` | `sr-writing` | Phase 9: Manuscript writing |
| `update` | `sr-update` | Phase 10: Living review |
| `studio` | `revman-studio` | Study-centric data entry |
| `calc` | `revman-calculator` | Study data calculator |
| `forest` | `revman-forest` | Forest plot rendering |
| `funnel` | `revman-funnel` | Funnel plot rendering |
| `prisma` | `revman-prisma` | PRISMA flow diagram |
| `export` | `revman-export` | Export review |

For all routes: skills exist. Route normally.

---

## Phase 2: Active Review Context

Before routing to any phase command (`pico` through `export`), verify an active review exists:

1. Check if `.revmanrc` exists in the workspace root.
2. If not, reply: "No active review. Create one with `revman new` or open one with `revman list` / `revman open`."
3. Read `.revmanrc` to get `active_review`.
4. Verify `reviews/<active_review>/` exists.
5. If not, warn: "Active review `{name}` not found. Use `revman list` to see available reviews."

If `.revmanrc` exists and active review is valid, prepend context to the phase skill invocation:

```
Context: Active review is "{title}" (reviews/{short_name}/)
```

---

## Phase 3: Dashboard (bare `revman`)

When the user types `revman` with no command:

1. Check `.revmanrc` for active review. If none exists, reply:

```
No active review.

Available commands:
  revman new "<title>"   Create a new review
  revman list            List existing reviews
  revman help            Show all commands
```

2. If active review exists, read `reviews/<name>/.revman/review.json` and `progress.json`.
3. Show:

```
Review: {title}  ({review_type} · {field})
Status: {status}  |  Version: {version}  |  Studies: {total_studies} total / {included_studies} included

Phase           Status
─────           ──────
PICO            {status}
Protocol        {status}
Search          {status}
Screening       {status}
Extraction      {status}
Risk of Bias    {status}
Synthesis       {status}
GRADE           {status}
Writing         {status}
Update          {status}

Next command: revman {next_phase}
```

4. `next_phase` is the first phase with status `not_started`.

---

## Phase 4: Handoff

When routing to a skill:

1. Load the target skill: `skill({ name: "revman-project" })` or `skill({ name: "sr-pico" })` etc.
2. Pass the full context: active review path, args, flags.
3. Do NOT duplicate work — load the skill and let it handle the command.

For project commands, load `revman-project` skill with the parsed command and args as context:

```
Routing to revman-project
Command: {cmd}
Args: {args}
Active review: {short_name} (from .revmanrc if applicable)
```

For phase commands, load the target sr-* skill with context:

```
Routing to {skill_name}
Active review: {short_name} at reviews/{short_name}/
Phase: {phase_name}
```

---

## Phase 5: Help (`revman help`)

Read and display `references/command-reference.md`.

---

## Error Handling

| Situation | Response |
|-----------|----------|
| Unknown phase command | "Unknown command `{cmd}`. Type `revman help`." |
| No active review for phase | "No active review. Use `revman new` or `revman open` first." |
| Active review dir missing | "Active review `{name}` not found. Use `revman list`." |
| Skill not found | "Skill `{name}` not found. Is it installed?" |
| Future skill not implemented | "`{cmd}` not yet implemented. Planned for Phase 4." |
| Multiple commands in one message | Process only the first `revman ...` line. Ignore the rest. |
