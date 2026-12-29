# Changelog

Records notable changes to the `aidlc-retro` skill. The format is based on [Keep a Changelog](https://keepachangelog.com/), and versions follow [Semantic Versioning](https://semver.org/).

## [3.0.0]

### Added

- **`handoff` action** (`SKILL.md` § Reflect, `references/log.md`): for the project's code conventions, libraries and terminology, propose recording them in the TDD, playbook or glossary with `aidlc:foundation` instead of in a perspective.

### Changed

- **Hook follows the new structure** (`hooks/aidlc-hooks.js`): detects a violation when code is edited before `docs/services/` has been read; does not treat files in `docs/` and `.aidlc/` as code; writes no log when the user has clearly said there is no need to read the documents.
- **BREAKING — File locations** (whole skill): `.aidlc/retro/` and `.aidlc/perspectives/{type}.md`, with `{type}` as in the document's frontmatter.
- **A mistake repeated 3 times or more is also written to the perspective** (`SKILL.md` § Reflect): counted per entry in `feedback.md`; dropped the `wait` action, because under the old classification table a repeated mistake could never reach the perspective.
- **Violation of the rule to read documents** (`references/log.md`): writes `skill: docs-rule` instead of `steering-rule`.

## [2.1.0]

### Added

- **Direct feedback mode** (`SKILL.md` § Direct feedback): the user's feedback on an aidlc skill is written straight to `{retro_dir}/feedback.md`, not through the retro log — previously the keyword "feedback for a skill" had no matching flow.
- **"Do not use when" section** (`SKILL.md` § Overview): sprint retro meetings, postmortems, lessons learned about the project in general.

### Changed

- **Trigger keywords moved into `description` and made more specific** (`SKILL.md`): dropped standalone "retro", "rút kinh nghiệm" so sprint retro meetings are not picked up by mistake.

### Fixed

- **Hook treated retro log `.yml` as code** (`hooks/aidlc-hooks.js`): files in `{retro_dir}` are no longer blocked by the steering gate and no longer trigger a review reminder as if code had just been edited.

## [2.0.0]

### Added

- **Prune perspective mode** (`SKILL.md` § Prune perspective): on user request (e.g. after upgrading the model), go through each "AI mistake to avoid" item in the perspective and propose keep/delete; only delete the items the user confirms.

### Changed

- **BREAKING — Write threshold for perspective** (`SKILL.md` steps 3, 6, 7): project conventions/facts stated by the user → write immediately; lessons of the recurring-AI-mistake kind → only write once there are 3 occurrences (new action `wait`, the issue keeps `status: new` to accumulate).

## [1.1.0]

### Added

- **Steering-violation retro log** (`references/log.md`): when the Stop hook reports code edited while the session has not read steering → write an issue `skill: steering-rule`, `root_cause: not-followed`, without needing a user correction, to track how often it happens.

## [1.0.0]

### Added

- **Retro log writing** (`references/log.md`): called automatically by the Stop hook when the user corrects output of an aidlc skill. Writes silently to `{retro_dir}/{date}-{session}.yml`; each issue has `root_cause` (`project-pref` / `skill-gap` / `not-followed` / `one-off`), `target` and `status`.
- **Reflect** (`/aidlc:retro`): reads issues with `status: new`, updates `{perspective_dir}`, writes feedback for the plugin owner to `{retro_dir}/feedback.md` (with project data anonymized), marks them `applied` / `skipped` so they are not scanned again.
