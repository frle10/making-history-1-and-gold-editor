# Session notes

Working notes for continuing on this fork in a new session (written 2026-12-27, editor 4.4).

## Goals

1. Improve the editor on this fork, one branch per change, and later offer the good ones to the original project.
2. Build a demo scenario, "Rise of the Reich Demo", to learn what the editor can do.

## Repository setup

- `origin` = `frle10/making-history-1-and-gold-editor` (this fork), `upstream` = `avlopezparra/making-history-1-and-gold-editor`.
- Local clone: `D:\Projects\repos\making-history-1-and-gold-editor-fork`. The folder without `-fork` is an older clone of the
  original repo. Its uncommitted edits are now in the first two branches below.
- `gh` is set to use the fork by default. Pass `--repo` anyway when creating a PR, so nothing reaches upstream by accident.
- `.mcp.json` and `.claude/` (the modding skill) exist only locally, ignored through `.git/info/exclude`.
- The commit identity is set for this clone only and uses GitHub's noreply address.

**Start new branches from `upstream/main`, not from `main`.** `main` now has this file, and later the merged changes, which do
not belong in a PR to the original project:

```
git fetch upstream
git switch -c fix/my-change --no-track upstream/main
```

## Branches

Each has one commit on top of release 4.4 and a PR to this fork's `main`. When these notes were written, none was merged and
nothing had been sent upstream.

| Branch | Change |
|---|---|
| `feature/english-default` | English is the default language; Spanish and Russian can still be selected |
| `fix/detect-installed-game` | With no saved choice, start with an installed game instead of always MH1 |
| `fix/save-as-new-scenario-name` | A copied scenario gets its own `strScenario` in `game.xml` |
| `fix/default-tech-warnings` | Research with `bCompletedByDefault` no longer counts as missing (Validate and bulk units) |

Tested: `python tools/check_mh_mcp.py --juego gold` passes on each branch, each change was compared before and after on scratch
copies, and the four merge together without conflicts. Not tested: the editor pages and window, by hand.

## Demo scenario

Folder: `<Gold>\Modern Europe\system\scenarios\Rise of the Reich Demo`. It is not in this repository because it contains game files.

- Copied from "Rise of the Reich" (starts 30 January 1933). It has its own copies of the shared data files, so edits do not
  affect other scenarios.
- `Title.tga`, `Button.tga` and `ButtonOver.tga` carry a DEMO label, and `strScenario` was corrected by hand.
- Sweden, made more playable:

| | Original | Demo |
|---|---|---|
| Cities | 4 | 17 |
| Industry (IPUs) | 34 | 59 |
| Metals / Coal / Oil | 56 / 2 / 0 | 56 / 14 / 2 |
| Land units | 3 | 6 |

- New cities: Vasteras, Gavle, Orebro, Karlskrona, Lulea, Umea, Ostersund, Visby, Uppsala, Kiruna, Boras, Jonkoping, Sundsvall.
- New resources: Hoganas Coal Mine (7), Trollhattan Hydropower (5, counted as coal), Kvarntorp Shale Oil (2).
- New army: Stockholm Garrison (2 PreWarInfantry, 1 FieldArtillery).
- Kvarntorp Shale Oil, Varmland Foundry and Trollhattan Hydropower were moved away from Orebro and Goteborg.
- Left out because they would sit too close to another city: Halsingborg, Linkoping, Eskilstuna.

The first 12-city version was played and worked. The last round (five more cities, three moved resources) passed the editor's
checks but had not yet been confirmed in the game. Changes only show in a **new** game.

## Useful facts

- The scenario menu shows images (`Title.tga`, `Button.tga`, `ButtonOver.tga`), not the scenario's name.
- The single-player lobby lets you pick any country that has not surrendered; the eight featured ones are only highlighted.
- One unit of arms needs 1 oil, 1 coal and 1 metals.
- Maximum IPUs per city by factory tech level: 10 (level 1), 50 (level 2), 200 (level 3).
- In the official 1933 scenario the closest two cities are 0.57 map degrees apart. European cities are typically 0.8 to 1.0
  from a resource.
- The MCP server has no tools to create or move cities and resources. Use the HTTP API of `editor_server.py`:
  `/api/scen/create`, `/api/scen/move_point`, then `/api/scen/save`.

Way of working that went well: copy the scenario to a scratch folder, run a second server with `--escenarios`, edit and
validate there, run `convert_scenario.py --comprobar` and `event_lint.py`, then copy the changed files to the game with the game
closed. The demo starts from 32 errors and 259 warnings inherited from the official scenario; new edits should not add any.

## Next steps

- [ ] Review the four PRs, then merge the ones to keep into `main`.
- [ ] Contact the original developer about contributing, then send the kept branches as PRs.
- [ ] Reproduce a possible bug: after a scenario's files changed on disk, the MCP server still showed the old data, even after
      `save_scenario` with mode `discard`. It was correct later in the session; the cause is not known.
- [ ] Translate the Validate messages that still come back in Spanish through the MCP server.
- [ ] Confirm the latest Sweden map in the game.
- [ ] Make Sweden a featured nation with goals and a few decision events (ideas: iron ore exports to Germany, a Nordic
      defence pact).
- [ ] Rewrite the demo's intro text: it describes events of 1935-36, but the scenario starts in 1933.
