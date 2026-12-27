# CLAUDE.md

@AGENTS.md

The rest of this file covers what is specific to this fork.

## Git workflow

- `origin` is this fork (`frle10/making-history-1-and-gold-editor`), `upstream` is the original project
  (`avlopezparra/making-history-1-and-gold-editor`).
- One branch per change, started from `upstream/main`, never from `main`. `main` has fork-only commits (this file, merged
  changes) that do not belong in a PR to the original project:
  ```
  git fetch upstream
  git switch -c fix/my-change --no-track upstream/main
  ```
- This file is missing on those branches: switch back to `main` when the change is done.
- Changes only for this fork (such as this file) start from `main` instead.
- GitHub rejects direct pushes to `main`: every change goes through a PR to this fork's `main`. Always pass `--repo frle10/making-history-1-and-gold-editor` to `gh pr create` and `gh pr merge`.
- Send nothing to the original project unless the user asks for it.
- Merge with a merge commit and keep the branch: it is reused for the PR to the original project.
- This fork keeps the changelogs in `docs/changelog/` and the format notes in `docs/formats/`; upstream has them in the root. After
  merging an upstream release, move its new `CHANGELOG_*.md` there and update `body_path` in `build.yml`.
- `.mcp.json` and `.claude/` are local only (ignored through `.git/info/exclude`). Do not commit them.

## Testing

- After changing Python code that loads, validates, converts or saves scenarios, run `python tools/check_mh_mcp.py --juego gold`.
  It works on scratch copies and checks that the game folder is untouched. Use `--juego mh1` where only MH1 is installed.
- It does not cover the HTML pages or the desktop window. Say so when a change to them was not tried by hand.

## MCP server (`tools/mh_mcp.py`)

- A running server keeps the code it started with: reconnect it after editing `tools/`.
- It cannot create or move cities and resources. Use the HTTP API of `editor_server.py`: `/api/scen/create`,
  `/api/scen/move_point`, then `/api/scen/save`.

## Editing a scenario

1. Copy it to a scratch folder and start a second server there with `--escenarios` (see AGENTS.md).
2. Note the errors and warnings Validate already reports: official scenarios have many. New edits must not add any.
3. Edit, then check the scratch copy (without `--gold`, `event_lint.py` assumes MH1):
   ```
   python tools/convert_scenario.py --a gold --comprobar "<full path of the copy>"
   python tools/event_lint.py "<full path of the copy>" --gold
   ```
4. Copy the changed files to the game only when the user asks, with the game closed. Changes only show in a **new** game.

Game facts that are easy to get wrong:

- The scenario menu shows images (`Title.tga`, `Button.tga`, `ButtonOver.tga`), not the scenario's name.
- One unit of arms needs 1 oil, 1 coal and 1 metals.
- Maximum IPUs per city by factory tech level: 10 (level 1), 50 (level 2), 200 (level 3).
- City spacing in the official 1933 scenario: at least 0.57 map degrees between cities. European cities are typically 0.8 to
  1.0 from a resource.
