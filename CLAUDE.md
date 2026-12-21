<img src="brand/export/settings-guide-patch-128.png" width="72" align="right" alt="Settings Recovery Guide patch">

# Instructions for AI agents working in this repository

This repository is a public record of the MSFS 2024, NVIDIA and Windows settings on one simulator PC, so any setup
can be restored. It holds settings values and research only.

## Start every new chat here

Read `README.md`, `settings/current.md` and the newest entries in `CHANGELOG.md`.

Also read the CMGitR baseline (mcsyme11-byte/CMGitR): README road plan, CORE-RULES.md, NO-AI-SLOP.md. This
repository's own rules win, except that CMGitR's safety, privacy, confidentiality and accuracy rules are the
minimum.

## Privacy (this repository is public)

- **Never include:** PC names, Windows user names, personal file paths (write `%APPDATA%`, `%LOCALAPPDATA%` or
  "the sim's install folder" instead), Wi-Fi or network names, IP addresses, Xbox gamertags, VATSIM IDs or
  callsigns, email addresses other than the credit below, home location, or anything read from the PC that is not a
  setting value.
- **Screenshots** must be checked before committing: crop or blur gamertags, user names, taskbar and tray contents,
  and anything personal.
- **Always keep** the credit "Malcolm Syme · mcsyme11@gmail.com" (developer, copyright and contact) in the footer
  of every document.
- Before every commit, search the changed files for personal details (for example `grep -rni "users\\\\\|gamertag"`).

## Simulator files

- Never copy simulator files, aircraft files, Community add-ons, `UserCfg.opt` or other configuration files into
  this repository, and never suggest modifying, moving or deleting them. Record values read from the menus only.

## Keeping the record

- Record the current value before any change.
- Every change goes in `CHANGELOG.md`, newest first: date, local time, where, setting, old value, new value, result.
- Update `settings/current.md` in the same commit. Changed values not yet read back on screen carry
  "⚠ unconfirmed" until they are checked.
- When a setup is confirmed good, save it as a dated snapshot in `settings/` from `templates/snapshot-template.md`.
- Never edit a dated snapshot after it is recorded; add a new one instead.

## Writing style

Neutral, professional documentation, not conversation. Refer to Malcolm Syme as "the pilot" in the text (his name
and email stay in every credit line). Record decisions as dated facts ("Decided 2026-12-20: …"). Keep every number,
menu path and value exact. Menu paths use "›" between steps.

## Patch and footer for every document

The first line of every document is the mission patch (adopted 2026-12-20; the rules for each size are in
`brand/README.md`). Use the path relative to the document:

```
<img src="brand/export/settings-guide-patch-128.png" width="72" align="right" alt="Settings Recovery Guide patch">
```

The credit goes under a rule, with the trademark line under it as the last line:

```
---

<p align="center"><sub>MSFS 2024 Settings Recovery Guide · © 2026 Malcolm Syme · All rights reserved · <a href="mailto:mcsyme11@gmail.com">mcsyme11@gmail.com</a></sub></p>
<p align="center"><sub><i>The Settings Recovery Guide patch is a trademark of Malcolm Syme.</i></sub></p>
```

## Checks

Run once per clone: `sh dev/setup-workspace.sh`. Read the rules with `sh dev/read-rules.sh` (the commit check
refuses a commit while `CLAUDE.md` has changed since it was last read). Before every push:
`python3 dev/check_wording.py` must say `no problems`. GitHub runs the same check after every push. Never work
around a check.

---

<p align="center"><sub>MSFS 2024 Settings Recovery Guide · © 2026 Malcolm Syme · All rights reserved · <a href="mailto:mcsyme11@gmail.com">mcsyme11@gmail.com</a></sub></p>
<p align="center"><sub><i>The Settings Recovery Guide patch is a trademark of Malcolm Syme.</i></sub></p>
