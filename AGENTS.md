# Repository Guidelines

These instructions apply to the entire repository unless a more specific nested
`AGENTS.md` is added later.

## Sources of truth and scope

- Treat the current repository code, tests, configuration, and workflows as the
  source of truth. Old PR descriptions, release notes, prompts, and historical
  architecture notes can be stale.
- Before changing runtime architecture, migration, entity identity, diagnostics,
  translations, or release behavior, inspect the current implementation and the
  focused regression tests that protect it.
- If a requested change conflicts with current code or tests, report the
  discrepancy before expanding the scope.
- Keep one focused objective per PR. Do not mix runtime, migration, release,
  documentation, dependency/tooling, and cosmetic refactors unless they are
  inseparable for correctness.
- Prefer minimal diffs. Do not rename, reorder, move, or reformat unrelated code.

## Project structure

Pollen Levels is a Home Assistant custom integration distributed through the
built-in Marketplace since HA 2026.11 (publisher metadata keeps `hacs.json`).

- Integration code lives in `custom_components/pollenlevels/`.
- Home Assistant integration-surface tests and focused unit tests live in
  `tests/`; reusable API payloads belong in `tests/fixtures/`.
- Release/validation helpers live in `scripts/`.
- GitHub Actions workflows live in `.github/workflows/`.
- The translation source of truth is
  `custom_components/pollenlevels/translations/en.json`.

Keep platform-specific behavior in its existing modules and preserve the
coordinator-driven async design.

## Home Assistant upstream alignment and separate Core project

Pollen Levels remains a community custom integration through Marketplace,
not an upstream Home Assistant Core integration. This repository uses
current Home Assistant Core guidance as an upstream quality reference, but it is
not a staging tree for a future Core submission.

- A future Google Pollen integration for Home Assistant Core, likely named
  `Pollen`, will be designed from scratch in a separate clean project/repository.
- Reuse knowledge, evidence, behavioral lessons, and useful test ideas from
  Pollen Levels, but do not assume its code, storage architecture, IDs,
  migrations, entity contracts, helper layout, or Marketplace compatibility should be
  ported.
- Treat current official Home Assistant developer documentation and the
  Integration Quality Scale as quality references when they improve supported
  Marketplace behavior. Re-check requirements before relying on them because upstream
  rules evolve.
- Keep the repository's existing quality targets, including literal 100%
  statement coverage in `config_flow.py` and above 95% statement coverage in
  non-migration integration modules, as Pollen Levels quality standards. Do not
  interpret them as evidence of a pending direct Core port.
- Prefer supported public Home Assistant APIs and current idioms when they
  improve maintainability and compatibility for Pollen Levels itself.
- Do not extract `GooglePollenApiClient`, change manifest/translation/branding
  structure, remove Marketplace features, or otherwise reshape Pollen Levels solely to
  satisfy hypothetical future Core requirements. Such changes need an
  independent Marketplace benefit or requirement.
- Core-specific findings from historical audits, including external-library,
  `quality_scale.yaml`, `strings.json`, docs/brands, or initial-PR requirements,
  are learning material for the separate Core project, not Pollen Levels backlog
  unless a focused issue explicitly reframes them as Marketplace work.
- Treat issue #325 and earlier `Core-readiness` wording in this repository as
  historical quality/reference context, not as a roadmap to port this codebase.
- If the separate Core project starts, audit it from scratch against then-current
  upstream requirements in that project's own repository.

## v3 architecture invariants

The current storage/runtime model is deliberate and must not be flattened back
into the legacy one-entry-per-location design.

- One parent config entry represents one Google Pollen API key.
- Each configured location is a Home Assistant config subentry of type
  `location` under that parent.
- The API key remains parent-scoped. Shared options such as update interval and
  language remain parent-scoped.
- Legacy `forecast_days` and `create_forecast_sensors` keys are cleanup-only
  compatibility data from older releases; do not restore them as active options.
- Location title/name, latitude, longitude, and any migration-only legacy
  identity belong to the location subentry.
- Runtime state is per location: each loaded location has its own coordinator.
- Sensors and the `Update now` button are location-scoped and must be registered
  against the correct `config_subentry_id`.
- Setup, unload, and reload behavior must keep both the `sensor` and `button`
  platforms consistent with the configured subentries.
- A local setup failure must not unnecessarily prevent healthy sibling locations
  under the same parent from operating.
- Use supported public Home Assistant APIs. Do not invent private hooks to work
  around config-subentry lifecycle behavior.

## Migration and identity safety

Migration and registry identity are high-risk compatibility surfaces.

- Do not modify v2-to-v3 migration logic unless fixing a demonstrated migration
  bug. If a broader task appears to require it, report that discrepancy before
  changing migration behavior.
- Preserve existing `entity_id`, `unique_id`, device associations, dashboards,
  automations, and Recorder history across migration and reloads.
- Do not change legacy entry IDs, location identity semantics, device
  identifiers, `coordinator_identity_id()` / `coordinator_device_id()` behavior,
  or registry reassociation logic without focused regression coverage.
- Never delete or recreate registry objects merely to make a migration simpler
  when they can be safely preserved or reassociated.
- Migration changes require Home Assistant harness coverage for the affected
  scenarios. At minimum consider: one legacy location; multiple locations
  sharing one API key; locations using different API keys; mixed same-key and
  different-key entries; invalid or corrupt stored location data; a parent
  without locations; merging a residual legacy entry into an existing clean v3
  parent; registry reassociation; retry/idempotency behavior; and prerelease
  upgrade paths when applicable.
- Treat migration failures conservatively. If identity cannot be moved safely,
  preserving the legacy state and allowing a retry is preferable to silent
  history or registry loss.
- For v2-to-v3 user-facing migration guidance, keep the mandatory backup warning
  and state that downgrade to 2.x is unsupported without restoring that backup.

## Runtime lifecycle and manual refresh

- `pollenlevels.force_update` is a global service with an empty payload contract.
  It may refresh loaded active locations, but it must not refresh runtime
  coordinators whose location subentry has already been removed.
- The per-location `Update now` button refreshes only its own coordinator.
- Home Assistant may clean registry associations before in-memory runtime state
  has been reloaded after a subentry deletion. Treat that temporary stale state
  as an expected lifecycle condition rather than forcing unsupported hooks.
- Sensor and button setup must skip stale runtime locations consistently.
- Keep parent-level API requests serialized through the existing
  `GooglePollenApiClient`; do not bypass its request lock, quota cooldown, retry,
  or redaction behavior with ad-hoc HTTP calls.
- Use Home Assistant's shared aiohttp session when creating the client. Keep
  network I/O asynchronous, bounded by timeouts, and off the event-loop blocking
  path.
- Preserve cancellation semantics. Do not swallow `asyncio.CancelledError`.

## Forecast and entity contracts

- The Google Pollen forecast horizon is currently fixed to five days. Do not
  reintroduce obsolete configurable forecast-day or legacy per-day `_d1` / `_d2`
  entity modes as an unrelated change.
- Forecast information stays on the base entities. Preserve the public forecast
  attributes and semantics, including `forecast`, `tomorrow_*`, `d2_*`, `trend`,
  and `expected_peak`, unless the task explicitly changes that contract.
- Do not introduce separate forecast entities, alter forecast offsets or state
  types, or change stable unique-ID patterns as collateral cleanup.
- Do not impose a hardcoded universal plant catalogue or a strict plant-code
  whitelist. The API can expose region-specific plant codes, and the current
  runtime must remain tolerant of supported upstream codes.
- Keep defensive parsing proportional to the upstream API contract and observed
  behavior. Do not add broad schema machinery for purely hypothetical payloads.

## Diagnostics, privacy, and logging

Privacy and support diagnostics are part of the public maintenance contract.

- Real API keys and other secrets must never appear in diagnostics, logs,
  exceptions, Repairs, test fixtures, or PR/issue text. Use clearly synthetic
  credentials in tests and redact sensitive runtime values before surfacing
  them.
- Never log complete credential-bearing request URLs or precise coordinates.
- Treat API/provider errors, formatted tracebacks, `last_exception`, config-flow
  placeholders, Repairs, and DEBUG/ERROR logs as possible disclosure paths;
  never expose raw exception objects or tracebacks without redaction.
- When sanitizing a failure, consider the current request's credentials and
  coordinates, all stored sibling locations under its parent, and any submitted
  candidate API key plus the locations of an existing parent that owns it
  (including initial setup, reauth, and reconfigure). Prefer the existing
  `redact_sensitive_text_for_locations()` and
  `stored_location_coordinate_pairs()` helpers over independent filters.
- Redact before logging, displaying, or truncating rendered error text. If an
  exception is retained internally as `last_exception`, sanitize it at every
  exposure boundary. Test 401/403, sibling and candidate-owner coordinates,
  full tracebacks, and sentence-ending coordinate punctuation without masking
  unrelated numeric values.
- Diagnostics may expose only deliberately reduced location information; current
  coordinate examples are rounded to one decimal place.
- Preserve `registry_summary` and `runtime_summary` unless an explicit diagnostic
  contract change is requested.
- `runtime_summary.stale_location_count` and stale location IDs exist to explain
  temporary runtime state after subentry deletion; do not remove or repurpose
  them casually.
- Preserve failed-location diagnostics and their redaction semantics.
- `async_get_config_entry_diagnostics()` must not perform network I/O.

## Tooling and coding style

Use the repository's current locked toolchain rather than remembered versions
from older releases.

- Use the exact Python patch from `.python-version` for local development and
  modern CI parity. Home Assistant 2026.11 requires Python >=3.14.2. The package
  metadata keeps `requires-python` at `>=3.14`; do not infer runtime support for
  earlier 3.14 patch releases when the pinned Home Assistant harness requires a
  newer patch.
- Repository development and test validation use Linux or Linux containers. On
  Windows, use WSL2; native Windows Python/pytest is outside the validation
  contract.
- Use the exact uv version declared in `[tool.uv].required-version`.
- Keep direct validation dependencies exact and the committed `uv.lock`
  authoritative. Do not loosen pins or fresh-resolve dependencies as collateral
  work.
- Ruff is the single linter, import sorter, and formatter. Do not add Black back
  unless a dedicated tooling change explicitly reverses that decision.
- Ruff targets Python 3.14, line length 88, double quotes, and stable formatting
  with preview disabled; `pyproject.toml` is authoritative.
- Use modern Python typing: PEP 604 unions and built-in generics where
  applicable. Prefer `collections.abc` for runtime collection protocols.
- Keep imports Ruff/isort-clean. `custom_components.pollenlevels` is first-party.
- All code comments and docstrings must be in English.
- Repository-facing technical documentation, README text, FAQ text, PR text, and
  CHANGELOG entries should be in English unless a task explicitly requests
  another language.
- Do not use `print()`. Use `_LOGGER` without exposing secrets or precise
  location data.

## Translation and public API stability

- `custom_components/pollenlevels/translations/en.json` is the translation source
  of truth. Keep every bundled locale synchronized with its keyset.
- Do not add or rely on `strings.json` in this custom integration.
- Do not introduce `%key:` translation references.
- Do not rename existing translation keys, services/actions, entity IDs, unique
  IDs, device identifiers, or other public keys without an explicit requirement
  and appropriate compatibility tests.
- Keep `services.yaml` and translation/service behavior synchronized when the
  public service contract changes.

## Testing and defensive coding policy

- Write pytest tests named `test_<behavior>` in the matching `tests/test_*.py`
  module.
- Prefer official `pytest-homeassistant` for Home Assistant integration
  surfaces such as config/subentry flows, setup/unload/reload, platform entity
  registration, services, diagnostics, Repairs, registries, and migration.
- Keep lightweight unit tests for pure parsing, API-client behavior, redaction
  helpers, malformed payload edges, and targeted failure injection.
- Tests must not depend on real network calls or real API keys.
- Add defensive handling or regression tests when they protect public behavior,
  cover a real or observed failure, cover a new branch, prevent a likely
  exception from partially malformed upstream data, or document intentional
  compatibility/migration behavior.
- Do not add defensive code or tests solely because an arbitrary JSON shape can
  be imagined. Prefer the smallest fixture that demonstrates the contract.
- When touching subentry lifecycle or manual refresh behavior, cover active vs
  stale locations, correct subentry association, sibling isolation, and
  unload/reload behavior.
- When touching diagnostics, cover redaction and registry/runtime summaries.
- When touching identity or migration, use focused Home Assistant harness tests
  and verify registry associations explicitly.

## Build, test, and validation commands

Use the locked commands reflected by the current repository configuration:

- `uv lock --check`
- `uv sync --locked --only-group lint`
- `uv run --locked --no-sync ruff check .`
- `uv run --locked --no-sync ruff format --check .`
- `uv sync --locked --only-group test`
- `uv run --locked --no-sync python -m compileall -q custom_components tests`
- `PYTHONPATH=. uv run --locked --no-sync python -m pytest -q`

Run the narrowest relevant tests while developing, then the complete required
suite before merge.

Hosted validation includes locked Lint, Tests, Package Test, Workflow
Security, hassfest, Marketplace catalog validation via hacs/action, and
CodeQL where configured.
The daily official Home Assistant canary is advisory and fresh-resolving:
it does not replace locked CI or authorize a release. The HA 2026.11.0
minimum is fixed in `hacs.json` and independently retested from its frozen SHA-256 graph on every CI run, even
when the locked pair matches it. The baseline updater proposes reviewed
PRs; Renovate manages Actions/tooling PRs, with no automerge.

When editing GitHub Actions, preserve the repository's supply-chain and workflow
safety conventions: minimal `permissions`, appropriate `concurrency`, external
actions pinned to reviewed full commit SHAs with readable version comments,
`.python-version` via `python-version-file`, uv from `pyproject.toml`, and
`shell: bash` for steps using `set -euo pipefail`. Keep actionlint and zizmor
blocking and do not add broad security ignores to make a workflow pass.

For Tests, Minimum HA Compatibility, Lint, Package Test, hassfest and
Marketplace catalog validation, cancel superseded runs only within the same
PR. Give non-PR runs unique groups including run ID and attempt so pending
evidence is not replaced. Preserve deliberate serialization of state-changing
workflows.

The Workflow Security workflow also runs weekly and on manual dispatch. The
scheduled/manual Python dependency audit uses the repository-pinned uv and
OSV to inspect the locked release tooling group (lint and test), without
updating the lock or installing a new scanner. Treat findings as actionable
review evidence, not proof of a vulnerable integration release: the separate
minimum-HA requirements graph and host Home Assistant runtime are outside
this audit. Do not ignore findings or make this scheduled job a required PR
check without a separate reviewed decision.

## Commit, PR, and release discipline

- Use focused Conventional Commit subjects, for example
  `fix(client): honor quota cooldown` or `test: cover subentry removal`.
- PRs should explain the behavior change, scope, risks, and validation performed;
  link the owning issue when one exists.
- For strictly editorial documentation-only PRs, maintainers may use the
  existing `do-not-review` or `skip-review` label to opt out of automatic
  CodeRabbit review. Check the entire diff first: changes to review/agent
  policy, security/privacy guidance, CI/workflows, release behavior, runtime,
  migration, or public contracts still require normal review. This opt-out
  does not waive CI or human review requirements.
- Do not create tags or GitHub releases from a normal implementation PR.
- Do not change `custom_components/pollenlevels/manifest.json`, the project
  version in `pyproject.toml`, or the local project version in `uv.lock` unless
  the task is explicitly a release/version PR.
- Preserve manifest identity fields such as `domain`, `integration_type`, and
  `iot_class` unless a dedicated compatibility change explicitly requires them.
- A normal stable release-only PR should normally modify exactly
  `CHANGELOG.md`, `custom_components/pollenlevels/manifest.json`,
  `pyproject.toml`, and `uv.lock`, following `RELEASING.md`. The manifest,
  project, and local lockfile versions must stay synchronized.
- Keep release-only PRs limited to release metadata and the exact release notes
  unless a separate fix is required first.
- Let the Release workflow derive and create the release tag after validation;
  do not manually create or move tags to bypass the documented release path.
- Do not combine an unrelated runtime fix with migration, tooling, broad docs,
  dependency upgrades, or release preparation.

- Keep the README focused on the published user experience. Use the changelog
  and GitHub Releases for version history, and technical guides or issues for
  dated acceptance evidence and its limits.
- Check compatibility and versions against the maintained sources of truth.
  Keep current installation guidance and applicable migration, backup and
  recovery warnings when reorganizing documentation.

## Changelog / `CHANGELOG.md`

This section is the repository source of truth for changelog style.

- Do not add boilerplate, intro text, or an `## [Unreleased]` section
  automatically. If such a section already exists, leave it unless the task
  explicitly changes it.
- Version headings use `## [version] - YYYY-MM-DD` with an ASCII hyphen and stay
  in reverse chronological order. Match the version notation used by the
  current release metadata and changelog, for example `3.0.2` or `3.0.0rc4`.
- Inside each version use only: `### Added`, `### Changed`, `### Deprecated`,
  `### Removed`, `### Fixed`, and `### Security`.
- For breaking changes, keep one of those headings and prefix the bullet with
  `**Breaking change:**`; do not add a separate `### Breaking Changes` heading.
- Each change uses a hyphen followed by one space as the Markdown bullet marker.
  Wrap long bullets around 80-100 characters with indented continuation lines;
  do not insert blank lines inside a bullet or use `<br>`/trailing double spaces.
- Keep diffs minimal: never reflow unrelated historical entries or rename
  existing headings unless they clearly violate these rules.
- If comparison links exist at the bottom of the changelog, preserve the
  existing style and extend it only when required by a release task.
