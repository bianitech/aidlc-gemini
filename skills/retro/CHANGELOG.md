# Changelog

Records notable changes to the `aidlc-retro` skill. The format is based on [Keep a Changelog](https://keepachangelog.com/), and versions follow [Semantic Versioning](https://semver.org/).

## [1.1.0]

### Added

- **Steering-violation retro log** (`references/log.md`): when the Stop hook reports code edited while the session has not read steering → write an issue `skill: steering-rule`, `root_cause: not-followed`, without needing a user correction, to track how often it happens.

## [1.0.0]

### Added

- **Retro log writing** (`references/log.md`): called automatically by the Stop hook when the user corrects output of an aidlc skill. Writes silently to `{retro_dir}/{date}-{session}.yml`; each issue has `root_cause` (`project-pref` / `skill-gap` / `not-followed` / `one-off`), `target` and `status`.
- **Reflect** (`/aidlc:retro`): reads issues with `status: new`, updates `{perspective_dir}`, writes feedback for the plugin owner to `{retro_dir}/feedback.md` (with project data anonymized), marks them `applied` / `skipped` so they are not scanned again.
