# Changelog

## [5.0.2] - 2026-11-30

**Maintenance release for Home Assistant 2026.11.0 or newer.** No intended
changes to entity/device identity, storage migrations, public forecasts,
services, or the minimum supported Home Assistant version.

### Changed

- Use Home Assistant's typed entry keys for setup retry and migration
  reconciliation state, preserving their lifetimes across reloads (#536).
- Simplify location Repairs cleanup by using the Issue Registry as the sole
  source of truth. Strengthen regression tests for automatic retry, recovery,
  and selective cleanup of persisted, dismissed, and inactive Repairs (#536).
- Refresh locked development tooling and the official Home Assistant 2026.11.3
  test baseline while retaining the independent 2026.11.0 compatibility lane.
  Improve reviewed dependency updates and isolate branch digest maturity
  checks (#517, #525, #527–#530, #537).

### Security

- Add Gitleaks PR secret scanning and reachable Git history auditing to the
  development process (#523, #524). These checks do not imply a runtime
  vulnerability was found or fixed.

Before upgrading, keep a complete Home Assistant backup and back up any
external Recorder database separately. For upgrades from 4.x or older, follow
[the 5.0 preparation guide](PREPARATION_5.0.md); replacing 5.x integration
files with 4.x files after migration is not a supported downgrade. Real
historical upgrade and restore trials remain deferred, not certified.

## [5.0.1] - 2026-11-20

**Maintenance release for Home Assistant 2026.11.0 or newer.** No intended
changes to storage migrations, entity/device identity, public forecasts,
services, or the minimum supported Home Assistant version.

### Security

- Redact API keys and precise coordinates across additional setup, loaded
  refresh, reauthentication, reconfiguration, and Repairs error paths,
  including sibling locations and the existing owner of a submitted API key
  (#509, #510, #513). Preserve existing authentication, HTTP error, retry,
  and cancellation behavior.
- Correct coordinate redaction at sentence-final punctuation without masking
  distinct longer decimal values (#513).

### Changed

- Consolidate internal forecast attribute collection, initial-data readiness,
  configuration defaults, location validation, stored-coordinate collection,
  and pollen-index field extraction while preserving public behavior
  (#504, #505, #506, #507, #511, #512).
- Improve secret-scan exclusions, test timing reporting, and asynchronous
  refresh-test synchronization without altering integration runtime behavior
  (#502, #503, #508).

## [5.0.0] - 2026-11-16

**Stable 5.0 release candidate for Home Assistant 2026.11.0 or newer.**
This promotes the tested `5.0.0b1` line without changes to the integration
runtime, public entities, storage migration, or Google Pollen API contract.
The candidate is not published until the separate manual release procedure.

### Changed

- **Breaking change:** Home Assistant 2026.11.0 or newer is required.
  Users running Home Assistant 2026.5–2026.10 should remain on Pollen Levels
  4.0.3 until they upgrade Home Assistant.
- Continue installing and updating existing Pollen Levels installations in
  place through the built-in Marketplace. Do not uninstall and re-add the
  integration to switch from legacy HACS.
- Retain the beta's parent API-key/location-subentry structure, existing entity
  identities, five-day forecast attributes, services and manual update buttons.
- Refresh the development/CI tooling to the official Home Assistant
  2026.11.1 test pair and updated uv/Ruff pins (#495–#497); align the release
  policy with the maintainer's no-rollback-rehearsal decision (#498).
- **Migration limitation:** regression tests exercise simulated 2.3.0 and
  4.0.3 layouts with persisted registries and SQLite Recorder using the
  modern Home Assistant test harness (#475, #476). Authentic old Home Assistant
  backups, historical long-term-statistics continuity and a complete
  legacy HACS-to-Marketplace takeover have **not** been manually certified.
  Such trials are deferred, not passed; see #226 and #452. A stable-release
  decision must explicitly accept any remaining risk.

### Security

- Authenticated GitHub Security check on 2026-11-16 found zero open
  Dependabot, CodeQL/code-scanning and secret-scanning alerts. CodeQL is
  configured and ran on Python and GitHub Actions; historical finding #11
  remains dismissed as a documented false positive. Security-tool coverage
  is not a guarantee that all possible vulnerabilities are absent.
- **Before upgrading**, create and retain a complete off-device Home
  Assistant backup, including configuration, registries and Recorder; back up
  any external Recorder database separately and preserve recovery credentials.
- **No supported in-place downgrade:** reinstalling 4.x integration files
  after the 5.0 storage migration is unsafe. Recovery from a consistent full
  pre-upgrade backup is a distinct procedure that has **not** been rehearsed
  or certified for this release; a rollback drill is not a release gate.
  See [PREPARATION_5.0.md](PREPARATION_5.0.md).

## [5.0.0b1] - 2026-11-08

**Opt-in beta for Home Assistant 2026.11.0 or newer.** This is a testing
prerelease, not the stable 5.0 release. The latest stable Pollen Levels
version remains 4.0.3.

### Added

- Expanded synthetic persisted migration regression coverage for 2.3.0 and
  4.0.3 data layouts: two API keys, three locations, renamed entity IDs,
  identity/subentry retention, live sensor setup, and SQLite Recorder
  history before and after migration (#475, #476).
- Strengthened draft-first release validation, dry-run testing, ZIP integrity
  and reproducibility, and protected release publication (#479–#485).
  Post-normalization main passed 1,005 tests, coverage gates, CodeQL and
  required CI; its validation-only Release rehearsal also passed.

### Changed

- **Breaking change:** Pollen Levels 5.0 requires Home Assistant 2026.11.0
  or newer, whereas Pollen Levels 4.0.3 supports Home Assistant 2026.5.0
  or newer. Upgrade Home Assistant before upgrading to this beta.
- Retained the parent API-key/location-subentry architecture, entity and
  device identities, five-day forecast attributes, services, and per-location
  update buttons. No intentional public API or Google Pollen data-contract
  changes since 5.0.0a2.
- Consolidated internal forecast-map handling, summary cache refresh,
  multi-location diagnostics/Repairs redaction, and device-info construction
  without changing expected behavior (#487–#490).
- Continue updating existing installations in place through the built-in
  Marketplace; do not uninstall and re-add Pollen Levels.
- **Beta limitation:** migration tests use synthetic persisted Home Assistant
  2026.11 layouts, not genuine historical 2.3.0/4.0.3 HAOS backups.
  Full HACS-to-Marketplace takeover, long-term-statistics continuity and
  backup-restoration acceptance are still pending before stable 5.0
  (#226, #452).
- Beta testers should verify locations, renamed entity IDs, history,
  automations, and forecast/dashboard card views after restarting.
  Report reproducible problems using sanitized diagnostics only, never
  API credentials or raw storage files.

### Security

- Removed temporary Home Assistant 2026.11 dependency-maturity exceptions,
  restoring the normal three-day locked supply-chain cooldown (#473, #491).
- **Before upgrading**, make a complete recoverable Home Assistant backup,
  including configuration, registries and Recorder. Keep a copy off-device
  with any encryption recovery key; back up external Recorder separately.
- **Rollback precaution:** merely reinstalling 4.0.3 integration files is
  unsafe after a stored migration. Restore the corresponding pre-upgrade
  configuration, registries and database from a consistent backup.
  See the [5.0 upgrade and recovery guide](PREPARATION_5.0.md).

## [5.0.0a2] - 2026-11-06

**Experimental alpha candidate, not a stable release.** Minimum Home Assistant
**2026.11.0**. This alpha is intended for supervised real-world installation,
migration, Marketplace, Registry and Recorder validation before beta/stable.
The last public stable Pollen Levels release remains **4.0.3**.

This snapshot changes the development baseline and release packaging; it does
**not** alter the immutable `v5.0.0a1` alpha or its published assets.

### Changed

- **Breaking change:** The forthcoming 5.0 support floor is **Home Assistant
  2026.11.0**. Previous 4.0.3 compatibility with HA 2026.5 is retained only in
  the public 4.0.3 release, not the future 5.0 line.
- Migrated the v5 development/test harness from PHACC to official
  `pytest-homeassistant==2026.11.0` matching `homeassistant==2026.11.0`;
  regenerated the locked dependency graph and updated imports (#465, #466).
- Updated README, contributing/release guidance and the 5.0 preparation plan
  for Home Assistant's built-in **Marketplace**, replacing the former HACS UI.
  The publisher `hacs.json`, catalogue validator and release ZIP stay intact.
- Fixed the compatibility floor at HA 2026.11.0, avoiding redundant tests when
  the current pinned baseline already equals the floor. The daily official
  stable canary remains advisory; the baseline updater proposes reviewed,
  non-automerge PRs after the three-day maturity period.
- Reviewed and aligned Renovate GH Actions update policies and security-only
  Dependabot settings with the current official HA test packages.

### Fixed

- Adjusted HA 2026.11 Registry-unavailability assertions without weakening
  eventual entity/device identity retry checks, and used the official Recorder
  commit barrier for historical state persistence tests (#465, #466).
- Added an explicit Recorder commit barrier before SQL queries in the
  pre-migration and post-migration persisted-history regression tests.

### Security

- Preserved exact locked dependencies, action SHA pinning, narrow workflow
  permissions, CodeQL and full-suite coverage checks. Modern Release validation
  applies per-module coverage to its selected snapshot. Only historical
  snapshots predating the checker retain their original test path; all new
  5.x candidates must include coverage tooling and declare the HA 2026.11
  floor. The bounded GA dependency-age bootstrap expires
  on 2026-11-10; routine maturity controls remain in force.
- Full real-world migration/Recorder/Marketplace and security acceptance
  remain required before any stable 5.0 release (#452, #226).

## [5.0.0a1] - 2026-10-30

Experimental alpha for voluntary testing; **not production-ready**. Validated
against Home Assistant **2026.10.4**, PHACC **0.13.375** and Python 3.14.
The intended final 5.0 minimum is a separately validated stable HA 2026.11.x.

### Changed

- **Breaking change:** Raised the minimum Home Assistant version for this
  alpha only to **2026.10.4** to use its modern Device Registry contracts.
  Pollen Levels 4.0.3 remains the public stable for HA 2026.5.0 and newer.
- Modernized single-owner device association reads and atomic device moves
  between parent config entries and location subentries (#456, #457).
- Removed obsolete migration manager compatibility adapters (#458).
- Updated locked current and minimum test environments to HA 2026.10.4 /
  PHACC 0.13.375, with expanded real-HA registry and migration regression
  coverage. These tests do not replace real historical-install upgrades.
- No new pollen sensors, entity types or visible forecast functionality.
  Existing type/plant codes, summary and forecast attributes are unchanged.
- Back up the complete persistent Home Assistant configuration, Registry
  and Recorder data before upgrading. On HAOS, use a full off-device backup
  with its encryption key; on HA Container/TrueNAS, stop the container
  before a consistent snapshot/copy of its mounted config and SQLite
  database, and store a restore-capable copy off-NAS. Back up any external
  Recorder database separately. Reinstalling 4.0.3 files alone cannot
  reverse Registry/database migrations.
- This temporary HA 2026.10.4 alpha floor does not change the intended
  final 5.0 minimum, which is a tested stable HA 2026.11.x release.

### Fixed

- Reconciled migrated locations added while the target parent entry was
  setting up, so runtime locations converge with stored subentries (#455).
- Failed closed on registry reassociation errors and kept entity moves
  ahead of device moves during migration (#459).
- Added regression coverage for device ownership, legacy identifiers,
  Registry associations, safe retries and partial migration failures.

### Security

- Applied compatible fixes for multidict, urllib3 and certificate-related
  advisories in repository validation dependencies (#447, #453).
- Enforced the three-day dependency maturity policy on `uvx zizmor`
  (#461).
- Known limitation: HA 2026.10.4 pins Pillow 12.3.0, which still matches
  published vulnerability ranges. Do not override upstream HA constraints
  to silence dependency alerts. Use this alpha only for controlled testing.

## [4.0.3] - 2026-09-26

This patch release completes the post-4.0.2 internal hardening and repository
validation work while preserving the public integration contract and existing
entity/device identity.

### Changed

- Tightened internal Home Assistant typing and runtime contracts and removed
  compatibility paths that only supported incomplete test doubles.
- Required live pollen coordinators to use the real parent config entry and
  location subentry context while preserving the exact new and migrated identity
  formulas.
- Preserved real Home Assistant lifecycle handling for unloaded runtime data,
  stale or deleted subentries, refresh failures, cache expiry, and recovery paths.
- Refreshed locked repository tooling, hardened the automated Home Assistant test
  baseline updater, and promoted locked current validation to Home Assistant
  **2026.9.3** with `pytest-homeassistant-custom-component` **0.13.366**.
- Expanded regression coverage for subentry-removal races, new and migrated
  identity preservation, Registry associations, reload and restart-style setup,
  coordinator shutdown/timer cleanup, and minimum/current Home Assistant
  compatibility.
- Minimum supported Home Assistant version remains **2026.5.0**.
- No entity IDs, unique IDs, button IDs, device identifiers, Registry
  associations, service schemas, translations, migration behavior, or public
  sensor and forecast contracts change.
- Migration and Device Registry ownership modernization remains deferred to #226.

## [4.0.2] - 2026-09-18

### Changed

- Simplified internal runtime, validation, and supported Home Assistant/aiohttp
  compatibility paths without changing migration behavior, entity identities,
  or public sensor and forecast contracts.

### Fixed

- Prevented the 24-hour cache-expiry timer from being re-armed after coordinator
  shutdown when an in-flight `pollenlevels.force_update` refresh completes after
  unload.

## [4.0.1] - 2026-09-12

### Changed

- Removed the obsolete parent-coordinate runtime fallback so normal runtime
  operation relies only on configured location subentries, while preserving the
  pre-migration config-flow validation fallback used for legacy recovery.

### Fixed

- Redacted sensitive HTTP error data before truncation so bounded upstream error
  messages cannot retain fragments of API keys or precise configured
  coordinates.
- Revalidated captured `pollenlevels.force_update` targets immediately before
  refresh so locations removed while a global service call is already running
  are skipped safely.

## [4.0.0] - 2026-08-20

### Changed

- **Breaking change:** Raised the minimum supported Home Assistant version from
  2026.3.0 to 2026.5.0. Upgrade Home Assistant to 2026.5.0 or newer before
  updating Pollen Levels. Users remaining on Home Assistant 2026.3.x or 2026.4.x
  should remain on Pollen Levels 3.1.0.

- Added a blocking compatibility lane that runs the full test suite against the
  declared minimum Home Assistant version using a reproducible, hash-verified
  environment.
- Clarified the README, FAQ, Terms, and Privacy guidance to distinguish Google
  Maps Content caching, Pollen Levels' fixed 24-hour runtime cache, Home
  Assistant Recorder history, and Home Assistant-generated long-term statistics.
  Replaced the obsolete 3.1.0 statistics-removal guidance with 4.0.0 continuity
  guidance.

### Fixed

- Redacted API keys and precise configured coordinates from Home Assistant Repair
  placeholders and related setup-failure context.
- Restored long-term-statistics eligibility for current-day pollen type and plant
  sensors and `overall_pollen_risk_today`, returning the HACS compatibility
  behavior available before 3.1.0. Values remain Google's current-day forecasts.
  Retained statistics continue under the same identity, with a possible 3.1.0
  gap; manually deleted statistics cannot be reconstructed automatically.
- Discarded stale coordinator pollen snapshots after the fixed 24-hour runtime
  cache lifetime. Expired data is no longer kept indefinitely, so entities may
  become unavailable until a successful refresh restores fresh data.

## [3.1.0] - 2026-08-17

### Changed

- Removed `SensorStateClass.MEASUREMENT` from current-day pollen forecast sensors
  and the overall pollen risk today sensor so forecast-derived values no longer
  claim present-time measurement semantics or generate new long-term statistics.
  Existing long-term statistics are not removed automatically. Users upgrading
  from an earlier version should remove the obsolete forecast-derived statistics
  from **Settings → Developer Tools → Statistics**. Normal Recorder history
  continues to follow the user's Recorder retention settings.

### Fixed

- Bounded repeated location startup transport failures so multiple unavailable
  locations under one parent do not accumulate excessive sequential setup delays;
  Home Assistant retries the parent after repeated transport failures.
- Prevented defensive options-flow exception logging from exposing raw exception
  details that could include sensitive API-key or precise-location data.

## [3.0.2] - 2026-08-12

### Changed

- Declared Home Assistant platform concurrency explicitly so Update now button
  actions under the same parent are serialized while sensor polling remains
  coordinator-managed.
- Serialized Google Pollen API requests through each shared runtime client so
  sibling locations using the same API key cannot issue overlapping requests,
  while independent API-key clients remain independent.
- Updated the global `pollenlevels.force_update` action to keep locations under
  the same parent/API key sequential while allowing independent parents to
  refresh concurrently.

### Fixed

- Normalized Google pollen index values defensively across current state,
  forecast, summary, trend, and peak calculations, accepting only integer
  values from 0 through 5 while preserving valid non-index metadata.
- Released retryable HTTP 429 and 5xx responses before backoff so connections
  can be reused without changing retry classification or cancellation
  behavior.
- Honored valid long HTTP 429 `Retry-After` delays with shared client-local
  cooldowns instead of retrying too early, while retaining short inline retries
  and the safe fallback for missing, malformed, or non-positive values.

## [3.0.1] - 2026-08-09

### Added

- Added per-location `using_stale_data` and `last_payload_valid` diagnostics so
  support data clearly identifies cached pollen payload reuse after an invalid
  upstream response.

### Changed

- Aligned config-flow, runtime, and entity setup with the Home Assistant APIs
  supported by the current minimum version, removing obsolete compatibility
  fallbacks without changing the v3 migration or public entity and device
  identities.

### Fixed

- Removed deprecated config-subentry root `title` translation metadata to match
  current Home Assistant translation validation while retaining the localized
  entry type and setup-flow labels.

## [3.0.0] - 2026-08-02

### Added

- Added one parent config entry per API key with one config subentry per
  location and shared parent options.
- Added per-location sensors, devices, coordinators, and Update now buttons.
- Added `registry_summary` and `runtime_summary` diagnostics.

### Changed

- **Breaking change:** Consolidated v2 entries into the v3 parent/subentry
  architecture by API key while preserving entity IDs, unique IDs, devices,
  dashboards, automations, and Recorder history.
- **Breaking change:** Removed separate D+1 and D+2 entities while retaining
  `forecast`, `tomorrow_*`, `d2_*`, `trend`, and `expected_peak` attributes.
- A Home Assistant backup is mandatory before upgrading from 2.x. Downgrading
  to 2.x is unsupported without restoring that backup.

### Fixed

- Filtered stale deleted locations from `pollenlevels.force_update`.
- Added automatic reauthentication for expired Google API keys.

## [3.0.0rc4] - 2026-08-01

### Fixed

- Google HTTP 400 responses containing `API key expired. Please renew the API key.`
  are now classified as authentication failures instead of generic update failures.
- Home Assistant now starts the automatic reauthentication flow instead of
  leaving the parent entry in setup retry.
- Recovery with a valid replacement API key reloads the parent and active
  location subentries.
- Regression coverage verifies that entity IDs, unique IDs, device IDs, config
  subentry associations, device identifiers, and device registry identities
  remain unchanged.
- Unrelated HTTP 400 responses remain `UpdateFailed`.

## [3.0.0rc3] - 2026-07-11

### Added

- Added public Terms of Use and a Privacy Policy covering the integration's
  local Home Assistant storage, direct Google Maps Pollen API requests,
  diagnostics, Recorder behavior, data retention, attribution, and user
  responsibilities.
- Added focused regression checks to keep the public legal links, Google Maps
  attribution, and retention guidance present in README, Terms, Privacy, and
  FAQ documentation.

### Changed

- Updated visible pollen data attribution to
  `Google Maps — Source: Includes pollen data from Google`.
- Kept `forecast`, `tomorrow_*`, `d2_*`, `trend`, and `expected_peak`
  available in live Home Assistant state while excluding those
  future-forecast-derived attributes from Recorder persistence.
- Limited stale Google Pollen forecast payload reuse to a maximum of 24 hours.
- Expanded README and FAQ guidance for API-key handling, data sent directly to
  Google, Home Assistant Recorder persistence, and the applicable 24-hour and
  365-day retention limits.
- Replaced Black with Ruff formatter so Ruff now handles linting, import
  ordering, and formatting with a rolling minimum version of `ruff>=0.15`.
- Confirmed RC3 does not change v3 migration behavior, entity IDs, unique IDs,
  device identifiers, entity count, forecast offsets, service schemas,
  translation keys, or the parent/subentry architecture.

### Fixed

- Fixed the global `pollenlevels.force_update` action so per-location refresh
  failures handled internally by Home Assistant's `DataUpdateCoordinator` are
  still reported.
- Kept refreshing healthy locations when another location fails, while
  preserving cancellation handling, stale-location filtering, sequential
  refresh behavior, and privacy-safe failure messages.

## [3.0.0rc2] - 2026-06-27

### Changed

- Hardened repeated per-location setup failure Repairs so they persist across
  restarts until the affected location loads successfully or is removed.
- Added README badges for Python 3.14, lint validation, and CodeQL enabled
  status.
- Confirmed this RC2 hardening does not change migration behavior, entity IDs,
  device identifiers, unique IDs, services, or public attributes.
- Added focused tests for the persistent Repair issue and stale removed-subentry
  `pollenlevels.force_update` behavior.
- Hardened CI validation by running package checks on pull requests, using
  `python -m pytest`, cleaning legacy branch triggers, and removing the
  auto-format workflow.
- Migrated Home Assistant harness HTTP mocks from `aioresponses` to `aiointercept`
  so tests remain compatible with `pytest-homeassistant-custom-component>=0.13.341`
  and `aiohttp` 3.14+.

### Fixed

- Fixed stale persistent location setup Repair issues that could remain after
  deleting a location or removing the integration after a Home Assistant restart.
- Location Repair cleanup now checks Home Assistant's persistent issue registry
  in addition to runtime bookkeeping, and config entry removal clears entry-owned
  location Repairs and setup retry state.

## [3.0.0rc1] - 2026-06-20

### Changed

- Clarified that Google `plantInfo.code` values are stable across tested API
  languages and are used for plant sensor identity, while localized
  `displayName` values only affect visible names and attributes.
- Removed the unused `is_auth_error` field from failed location diagnostics.
  Authentication failures are handled at the parent/API-key level, so failed
  location diagnostics no longer expose this per-location authentication flag.
- Clarified the v3 beta documentation for partial location setup during startup
  and documented that diagnostics may include Home Assistant internal `entry_id`
  and `subentry_id` values.

## [3.0.0b5] - 2026-06-14

### Added

- Added conservative partial setup for v3 location subentries. When one
  location has a local non-auth setup failure, healthy locations under the same
  parent API key can continue loading.
- Added per-location setup failure runtime metadata exposed through diagnostics
  under `failed_locations`.
- Added a Home Assistant Repair warning for repeated isolated location setup
  failures, with privacy-safe details and guidance to reload the parent entry
  after fixing the affected location.
- Added Home Assistant harness coverage for setup, subentry flows, services,
  diagnostics, platform entity registration, and the fixed 5-day API request.

### Changed

- Sensors, `Update now` buttons, and the global `pollenlevels.force_update`
  action now operate only on successfully loaded runtime locations.
- Runtime diagnostics now distinguish loaded, failed, and stale locations
  through separate summary fields.
- Retryable partial setup failures now schedule a conservative automatic parent
  reload before surfacing the per-location Repair warning.
- Replaced duplicated lightweight stub tests with Home Assistant harness tests
  where the real runtime path now provides equivalent coverage.

### Fixed

- Prevented one invalid or temporarily unavailable location subentry from
  blocking other healthy locations under the same parent entry.
- Cleared location setup failure Repair warnings automatically when the affected
  location loads successfully after a reload.
- Cleared stale per-location Repair warnings automatically when the affected
  location subentry has been removed.
- Avoided relying on Home Assistant issue registry internals when cleaning stale
  per-location Repair warnings.
- Corrected failed-location diagnostics so invalid stored locations are not
  marked as reload-retryable.
- Kept failed-location registry entries untouched so existing entities and
  recorder history are not removed because of a local setup failure.
- Localized the new setup failure Repair warning across all supported locales.
- Removed legacy single-location duplicate fields from diagnostics. In v3,
  per-location diagnostics are now exposed only under `locations`, avoiding
  misleading top-level data copied from the first location.
- Passed the config entry into the data update coordinator when supported by
  Home Assistant, preserving compatibility with newer coordinator contracts.
- Ignored invalid stored API language codes instead of sending malformed
  `languageCode` values to Google.

## [3.0.0b4] - 2026-06-11

### Changed

- Forecast days are now fixed at 5 for all entries and locations, so all users
  get the maximum forecast horizon supported by the Google Maps Pollen API.
- Removed the configuration options for forecast days and separate per-day TYPE
  forecast sensors from setup and options flows.
- **Breaking change:** Removed optional per-day pollen TYPE forecast sensors
  ending in `_d1` and `_d2`. Forecast data remains available through attributes
  on the base pollen type, plant, and summary sensors, including `forecast`,
  `tomorrow_*`, `d2_*`, `trend`, and `expected_peak`.
- This beta intentionally brings the `_d1` and `_d2` cleanup forward so the
  fixed 5-day forecast model, legacy entity cleanup, and Repair warning can be
  tested together before the release candidate.
- Existing entries with stored `forecast_days` or `create_forecast_sensors`
  options are upgraded automatically. Legacy `_d1` and `_d2` entity registry
  entries owned by Pollen Levels are removed during setup/reload.

### Fixed

- Added a Home Assistant Repair issue when stored Pollen Levels location
  data is invalid, so users get visible guidance to delete/recreate the
  affected location or restore a backup.
- Added a Home Assistant Repair warning when legacy per-day forecast sensors or
  options are detected, so users know to update dashboards, automations,
  templates, and custom cards that still reference `_d1` or `_d2` entities.

## [3.0.0b3] - 2026-06-09

### Added

- Exposed plant-style forecast attributes on the overall pollen risk summary
  sensor so compatible Lovelace cards can render upcoming-day general pollen
  risk values.

### Changed

- Extracted duplicated coordinator identity, device identifier, API key, and
  location unique ID helpers into shared utilities without changing entity IDs,
  device IDs, diagnostics, or migration behavior.

### Fixed

- Propagated `asyncio.CancelledError` from the global `pollenlevels.force_update`
  action so Home Assistant shutdown, reload, and task cancellation are not
  swallowed.
- Accepted current-day `plant_` pollen payload keys during sensor setup so
  valid plant-only data is not treated as missing pollen data.

## [3.0.0b2] - 2026-06-07

### Changed

- Reiterated that this is still a beta pre-release for the v3 config subentry
  migration.
- Reminded users to create a Home Assistant backup before upgrading from `2.x`.
- Clarified that downgrading from `3.x` to `2.x` is not supported without
  restoring a backup.

### Fixed

- Prevent deleted location subentries from temporarily recreating sensors or
  update buttons from stale runtime data before the parent entry is reloaded.
- Keep stale runtime location filtering consistent across sensor setup, update
  button setup, and the `pollenlevels.force_update` service.

## [3.0.0b1] - 2026-06-05

### Changed
- Promoted the v3 config subentries migration from alpha to beta for wider
  real-world validation.
- Documented the beta upgrade path and clarified that downgrading to Pollen
  Levels 2.x after the v3 subentry migration is not supported.
- Aligned release metadata for the beta package.

### Fixed
- Hardened v3 migration against invalid legacy location subentries before setup
  can reuse them.
- Redacted API keys and exact coordinates from user-controlled diagnostics
  titles across legacy, subentry, and runtime locations.
- Clarified duplicate API-key errors during setup, reauthentication, and
  reconfiguration.
- Updated migration retry logs so partial migration preparation is not described
  as fully unchanged.
- Avoided logging user-controlled setup/config-flow text that may accidentally
  contain secrets.
- Corrected README wording about multi-location startup behavior during beta
  validation.
- Hardened v3 beta setup against duplicate API-key fallback detection, partial
  legacy coordinates, missing button runtime data, and expected abort flow
  handling.

## [3.0.0a4] - 2026-06-05
### Fixed
- Hardened Google Pollen `dailyInfo` validation during config flow.
- Prevented invalid or partial legacy coordinates from being migrated into v3
  location subentries.
- Aborted API-key group migration safely when any grouped legacy entry has
  invalid coordinates.
- Prevented partial parent setup when one configured location fails initial
  refresh.
- Kept parent entries without location subentries supported with an empty
  runtime.

## [3.0.0a3] - 2026-06-02
### Fixed
- Skipped stale runtime location coordinators after a location subentry is
  removed, preventing manual refreshes before the parent entry reloads.
- Reported stale runtime locations in diagnostics while excluding them from the
  normal active location diagnostics block.

## [3.0.0a2] - 2026-06-02
### Fixed
- Repaired v3 migration of surviving legacy parent entity and device registry
  links so migrated entities remain associated with their location subentry and
  preserve history.
- Removed residual legacy non-subentry device associations after attaching the
  surviving parent device to its migrated location subentry.
- Added registry migration diagnostics and migration summary logging to verify
  entity/device subentry associations after migration.

## [3.0.0a1] - 2026-06-01
### Changed
- First v3 alpha release for validating the Home Assistant config subentry
  migration before later pre-releases.
- **Breaking change:** Migrated configuration storage to Home Assistant config
  subentries. After upgrading to 3.0.0a1, downgrading to Pollen Levels 2.x is not
  supported and may require removing and recreating the integration. Create a
  Home Assistant backup before upgrading.
- Converted each Pollen Levels entry into a parent API-key entry with location
  subentries and one coordinator per location.
- Consolidated legacy entries that share the same Google API key into one
  parent entry with multiple location subentries, moving each location under
  that parent and removing duplicate API-key entries after they are marked as
  merged.
- Updated setup, sensors, button entities, diagnostics, and the
  `pollenlevels.force_update` service to handle multiple location subentries
  under one parent entry.
- Limited the global `pollenlevels.force_update` service to refresh location
  coordinators sequentially to avoid request bursts.
- Preserved migrated entity unique IDs by storing the legacy entry ID on the
  migrated location subentry.
- Moved entity and device registry links from merged legacy entries to the
  parent location subentry when possible.
- Validated parent API-key reauth and reconfigure flows against configured
  locations until one location returns usable pollen data.

### Fixed
- Validated added and reconfigured location subentries against the Google Pollen
  API before saving them.
- Kept a parent entry available when one non-auth location refresh fails during
  setup, as long as at least one configured location loads successfully.
- Attached entity and device registry links for surviving legacy parent entries
  to their migrated location subentries.

## [2.3.0] - 2026-05-31
### Added
- Added the per-location "Update now" button entity to the stable release,
  promoted from v2.3.0b1 after validation in a real Home Assistant instance.

### Changed
- Documented the two manual refresh options in README and FAQ: the
  per-location "Update now" button and the global
  `pollenlevels.force_update` service.
- No additional runtime changes were made after v2.3.0b1.

## [2.3.0b1] - 2026-05-23
### Added
- Added a Home Assistant button platform with an "Update now" button entity for
  each configured Pollen Levels location.
- Added the button platform to integration setup so update buttons are loaded
  alongside sensor entities.

### Changed
- Isolated button platform tests with pytest fixtures and monkeypatch-based
  Home Assistant stubs.
- Centralized shared lightweight Home Assistant test stubs to reduce
  import-order coupling across platform and setup tests.
- Added deterministic integration module cleanup in tests so suites re-import
  Pollen Levels modules with their own local stubs.

## [2.2.2] - 2026-05-20
### Changed
- Aligned re-authentication and reconfiguration coordinate placeholders with
  the existing two-decimal visible device-name formatting while preserving
  full-precision stored and API coordinates.
- Documented the repository translation policy, keeping
  `translations/en.json` as the source of truth without `strings.json` or
  `%key:` references.
- Improved internal type annotations in config flow, coordinator, and sensor
  modules without changing runtime behavior.

## [2.2.1] - 2026-05-20
### Changed
- Modernized the options-flow reload path by using Home Assistant's
  `OptionsFlowWithReload` pattern instead of a manually registered config-entry
  update listener.
- Reduced visible coordinate precision in translated device-name placeholders to
  two decimal places while preserving full-precision coordinates for API
  requests and configuration.

### Fixed
- Avoided a possible duplicate coordinator refresh when adding sensor entities
  during setup, relying on the existing first coordinator refresh performed
  before platform setup.
- Preserved immediate reload behavior after options changes without reintroducing
  the legacy update-listener pattern.

## [2.2.0] - 2026-05-18
### Added
- Added stale-data expiration for malformed Google Pollen API payloads: cached
  coordinator data is now reused only while it remains within the effective TTL.
- Added repository guidance for future agent reviews to avoid overengineering
  defensive parsing and tests for highly unlikely upstream payload shapes.

### Changed
- Hardened HTTP and config-flow error redaction so API keys and precise
  coordinates are redacted from client and validation error messages.
- Centralized latitude and longitude validation across config flow and runtime
  setup.
- Centralized forecast sensor mode and forecast-days compatibility validation
  across setup and options flow.
- Cached daily summary sensor payloads per coordinator data object to avoid
  redundant `daily_summary(...)` recomputation for the same sensor update.
- Refactored coordinator forecast extraction to reuse shared private helpers for
  API date extraction, forecast entry construction, and forecast list
  construction.
- Aligned package, release, and regular test validation by compiling Python
  sources and running Ruff, Black, and pytest before release packaging.
- Audited and streamlined the test suite while preserving coverage for redaction,
  validation helpers, stale-data TTL behavior, forecast extraction, config flow
  validation, and Home Assistant setup flows.
- Polished documentation around API key sharing, Google Maps Platform
  pricing/quota verification, quota-cap latency, and Markdown callout
  formatting.

### Fixed
- Prevented indefinitely stale pollen data from remaining available when the API
  repeatedly returns missing or invalid `dailyInfo` after a previous successful
  refresh.
- Prevented malformed forecast date payloads from interrupting otherwise usable
  coordinator updates.
- Preserved D+1/D+2 type sensor shaping when forecast days contain missing
  indexes, malformed dates, or malformed forecast index payloads.
- Ensured config-flow error placeholders use safe fallback messages when upstream
  exception messages are empty.
- Prevented precise invalid stored coordinates from being logged during runtime
  setup failures.

## [2.2.0-beta1] - 2026-05-18
### Changed
- Refactored coordinator forecast extraction to reuse shared private helpers for
  API date extraction, forecast entry construction, and forecast list
  construction.
- Reused the shared forecast extraction path for both pollen type and plant
  forecast attributes while preserving existing public sensor states and
  attributes.
- Hardened coordinator API date extraction so malformed API date payloads return
  `None` instead of failing coordinator processing.
- Hardened forecast `indexInfo` handling so missing, empty, or malformed
  forecast index payloads keep the existing `has_index: false` behavior.

### Fixed
- Prevented malformed forecast date payloads from interrupting otherwise usable
  coordinator updates.
- Preserved D+1/D+2 type sensor shaping when forecast days contain missing
  indexes, malformed dates, or malformed forecast index payloads.

## [2.2.0-alpha2] - 2026-05-17
### Added
- Added stale-data expiration for malformed Google Pollen API payloads: cached
  coordinator data is now reused only while it remains within the effective TTL.
- Added an internal stale-data TTL calculated as the larger of 24 hours or twice
  the configured update interval, so installations using a 24-hour update
  interval can tolerate one missed malformed refresh before cached data expires.

### Fixed
- Prevented indefinitely stale pollen data from remaining available when the API
  repeatedly returns missing or invalid `dailyInfo` after a previous successful
  refresh.
- Preserved the short-term fallback for transient malformed `dailyInfo` payloads
  while allowing Home Assistant to mark entities unavailable once cached data has
  expired.

## [2.2.0-alpha1] - 2026-05-17
### Added
- Added the first alpha pre-release for the upcoming 2.2.0 cycle to validate
  hardening, validation, CI, and summary-sensor optimizations before the
  remaining coordinator changes.

### Changed
- Hardened HTTP and validation error redaction so API keys and precise
  coordinates are redacted from client and config-flow error messages.
- Centralized latitude and longitude validation across config flow and runtime
  setup.
- Centralized forecast sensor mode and forecast-days compatibility validation
  across setup and options flow.
- Cached daily summary sensor payloads per coordinator data object to avoid
  redundant `daily_summary(...)` recomputation for the same sensor update.
- Aligned the manual Package Test workflow with the release validation gate by
  running compile checks, Ruff, Black, and pytest before building the ZIP
  artifact.
- This is an alpha pre-release for validation and feedback.
- The remaining 2.2.0 plan still includes coordinator stale-data handling and
  forecast extraction cleanup before beta/rc/final releases.

### Fixed
- Preserved authentication classification for invalid Google Pollen API key
  messages while improving redaction coverage.
- Ensured config-flow error placeholders use safe fallback messages when upstream
  exception messages are empty.
- Prevented precise invalid stored coordinates from being logged during runtime
  setup failures.

## [2.1.1] - 2026-05-12
### Fixed
- Treated generic Google Pollen API 4xx responses containing invalid API key
  messages as authentication failures so Home Assistant can trigger
  reauthentication instead of reporting a connectivity error.

### Changed
- Refactored invalid API key classification in the Google Pollen API client to
  reuse a shared private helper across HTTP 403 and generic 4xx handling.

## [2.1.0] - 2026-05-07
### Added
- Added daily summary sensors for plants in season, overall pollen risk, and top
  pollen types.
- Added a diagnostics `daily_summary` snapshot mirroring the daily summary
  sensors for easier support troubleshooting.

## [2.0.0] - 2026-05-07
### Changed
- **Breaking change:** Raised the minimum supported Home Assistant version to
  2026.3.0.
- **Breaking change:** Dropped Python 3.13 compatibility and aligned the project
  with Python 3.14+.
- Updated CI and project metadata to test and document the Python 3.14 baseline.

## [1.9.7] - 2026-04-08
### Changed
- Aligned re-authentication/reconfiguration handling with Home Assistant's
  helper-based entry APIs (`_get_*_entry` and update/reload/abort helper path).
- Simplified reconfigure to a single real `reconfigure` config-flow step while
  preserving the existing helper-based update path.
- Moved reconfigure form translations from `config.step.reconfigure_confirm` to
  `config.step.reconfigure` across bundled locales.

### Fixed
- Preserved API-key-only refresh behavior during re-authentication and
  reconfiguration updates so option-owned fields are not reintroduced into
  config-entry data.

## [1.9.6] - 2026-04-06
### Changed
- Refactored config-flow API key confirmation handling to reuse a shared helper
  across re-authentication and reconfiguration steps, reducing duplication
  while preserving existing behavior.
- Aligned re-authentication/reconfiguration flow handling with Home Assistant's
  helper-based entry APIs (`_get_*_entry` and update/reload/abort helper path).
- Normalized the reconfigure step signature/shape to match current Home
  Assistant config-flow conventions while keeping the existing confirmation UX.
- Localized reconfiguration step labels/descriptions and success/failure abort
  messages across bundled translations.

### Fixed
- Prevented both reconfigure and re-auth flows from writing option-owned fields
  back into config-entry data when saving a refreshed API key.
- Preserved the API-key-only data refresh behavior while migrating reauth and
  reconfigure confirmations to the helper-based update path.

## [1.9.5] - 2026-03-02
### Changed
- Bumped GitHub Actions artifact upload to `actions/upload-artifact@v7`.
- Reused the shared Google Pollen API client for config-flow validation so setup now
  follows the same retries and HTTP error handling semantics as runtime updates.

### Fixed
- Restored user-facing fallback messages for setup timeout/network validation
  failures when upstream exception text is empty.
- Ensured config-flow always provides non-empty `{error_message}` placeholders
  for auth and update validation failures with category-appropriate fallback text.
- Classified setup quota errors via a dedicated client exception instead of
  matching `"HTTP 429"` in the error message, and clarified config-flow fallback
  message selection logic for maintainability.
- Trimmed redacted validation errors before fallback selection so whitespace-only
  messages no longer suppress user-facing setup error details.
- Replaced code-only HTTP placeholders (for example `HTTP 429`/`HTTP 500`) with
  friendly setup error fallbacks and normalized client HTTP message formatting for
  whitespace-only API error text.

## [1.9.4] - 2026-02-24
### Changed
- Updated release packaging automation for HACS `zip_release` by validating the
  integration-root ZIP layout, enabling strict release upload failure when
  `pollenlevels.zip` is missing, and aligning package-test artifact upload to
  `actions/upload-artifact@v6`.

## [1.9.3] - 2026-02-14
### Fixed
- Aligned config-flow API validation with runtime parsing by requiring `dailyInfo`
  to be a non-empty list of objects during setup validation.
- Prevented test cross-contamination in setup tests by using scoped monkeypatching
  for coordinator/client stubs instead of persistent module reassignment.
- Prevented disabled per-day sensors from being re-created during sensor setup by
  skipping `*_d1`/`*_d2` keys when effective forecast options disable them.
- Hardened coordinator parsing for malformed `dailyInfo` payloads by treating
  non-list/non-dict structures as invalid and preserving the last successful
  dataset when available.
- Normalized stored forecast sensor mode values during integration setup so
  legacy or whitespace-padded values no longer degrade silently to `none`.
- Ensured deterministic current-day plant sensor creation by sorting plant codes.
- Reject whitespace-only API keys at setup (defensive validation) and raise `ConfigEntryAuthFailed` with a clearer "Invalid API key" message.
- Mask API key input fields in config flow (password selector).
- Cleared entry runtime data when platform forwarding fails to avoid leaving a partially initialized state.
- Hardened `forecast_days` parsing during coordinator and sensor setup to tolerate malformed stored values without crashing.
- Improved test isolation by avoiding unconditional replacement of the global `aiohttp` module stub.
- Accepted numeric-string RGB channels from API color payloads by relying on shared
  channel normalization, while still ignoring non-numeric strings.
- Hardened HTTP 429 backoff by validating `Retry-After` values (rejecting non-finite,
  negative, and stale date-based delays) and clamping retry sleep to a safe bounded
  range.

### Changed
- Switched sensor setup iteration to use a validated local data snapshot for
  clearer and more consistent entity creation flow.
- Preserved legacy 4-decimal coordinate unique-id formatting to keep existing
  duplicate-location detection behavior stable across upgrades.
- Expanded regression coverage for disabled per-day sensor creation, malformed
  `dailyInfo` handling, setup mode normalization, and legacy duplicate
  detection behavior for coordinate-based unique IDs.
- Simplified plant parsing by removing redundant code checks (non-empty by construction).
- Deduplicated defensive integer parsing into a shared utility and aligned diagnostics
  with runtime/config-flow rules to reject non-finite or decimal values consistently.
- Clarified the per-day TYPE sensor range option text (D+2 creates both D+1 and D+2 sensors) across translations.

## [1.9.2] - 2026-02-13
### Fixed
- Re-raised `asyncio.CancelledError` during coordinator updates to avoid wrapping
  shutdown/reload cancellations as `UpdateFailed`.
- Validated config-entry coordinates as finite and in-range values before setup
  to avoid malformed requests and retry with `ConfigEntryNotReady` when invalid.

### Changed
- Reduced coordinator parsing overhead by building per-day type/plant lookup maps
  in a single pass and reusing them across forecast extraction.
- Reused cached day-0 plant maps for current-day plant sensors and sorted type-code
  processing for deterministic sensor key ordering.
- Normalized plant-code matching across days to keep plant forecast attributes
  populated even when API casing differs between days.
- Clamped diagnostics `request_params_example.days` to supported forecast ranges
  and handled non-finite values defensively.
- Hardened numeric parsing guards for config/options inputs and color channels
  to safely reject non-finite values without raising runtime errors.
- Dropped non-finite rounded coordinates in diagnostics request examples to keep
  support payloads consistent and safe.
- Kept plant `code` attributes in their day-0 API form while using normalized
  keys internally for cross-day forecast matching stability.
- Enforced integer-only parsing for numeric config/options fields to reject
  decimal inputs consistently.
- Strengthened diagnostics tests with active redaction behavior checks for secret
  fields in support payloads.
- Aligned runtime integer parsing with config-flow rules (reject non-integer
  numeric values) and reduced coordinator forecast overhead by reusing offset
  maps and plant-key lists during attribute enrichment.

## [1.9.1] - 2026-01-10
### Fixed
- Preserved the last successful coordinator data when the API response omits
  `dailyInfo`, avoiding empty entities after transient API glitches.
- Redacted API keys from config flow error placeholders derived from API responses
  to prevent secrets from appearing in setup errors.
- Cleared stale setup error placeholders when per-day sensor options are
  incompatible with the selected forecast days.
- Clarified diagnostics redaction flow: `async_redact_data` is a synchronous
  helper in HA Core (despite the name), ensuring diagnostics return the final
  redacted payload.
- Trimmed diagnostics payloads to avoid listing all data keys and to hide precise
  coordinates while keeping rounded location context for support.
- Updated the `pollenlevels.force_update` service to request a coordinator
  refresh and wait for completion before returning.
- Sanitized `pollenlevels.force_update` failure logging to avoid exposing raw
  exception details in warnings.
- Handled cancelled `force_update` refresh results explicitly to keep service
  logging and control flow consistent during shutdown/reload paths.
- Re-raised coordinator `CancelledError` during updates so shutdown/reload
  cancellations are not wrapped as `UpdateFailed`.

### Changed
- **Breaking change:** removed the `color_raw` attribute from pollen sensors to
  reduce state size; use `color_hex` or `color_rgb` instead.
- Refactored config flow HTTP validation to reduce duplicated error handling
  logic without changing behavior.
- Updated README attributes list to remove `color_raw` now that it is no longer
  exposed by sensors.
- Removed unused internal `color_raw` coordinator payload fields to reduce
  update payload size while keeping `color_hex`/`color_rgb` behavior unchanged.
- Clarified diagnostics coordinator access when `runtime_data` is missing,
  without changing diagnostics output.

## [1.9.0-rc1] - 2025-12-31
### Changed
- Moved runtime state to config entry `runtime_data` with a shared
  `GooglePollenApiClient` per entry while keeping existing sensor behaviour and
  identifiers unchanged.
- Updated sensors, diagnostics, and the `pollenlevels.force_update` service to
  read coordinators from runtime data so each entry reuses a single API client
  for Google Pollen requests.
- Treated HTTP 401 responses like 403 to surface `invalid_auth` during setup
  validation and runtime calls instead of generic connection errors.
- Restored API key validation during setup to raise `ConfigEntryAuthFailed`
  when the key is missing instead of retrying endlessly.
- Centralized config entry title normalization during setup so the cleaned
  device titles are reused across all sensors.
- Simplified metadata sensors by relying on inherited `unique_id` and
  `device_info` properties instead of redefining them.
- Updated the `force_update` service to queue coordinator refreshes via
  `async_request_refresh` and added service coverage for entries lacking
  runtime data.
- Cleared config entry `runtime_data` after unload to drop stale coordinator
  references and keep teardown tidy.
- Enabled forecast day count and per-day sensor mode selection during initial
  setup using dropdown selectors shared with the options flow to keep
  validation consistent.
- Enhanced setup validation to surface HTTP 401/403 API messages safely via the
  form error placeholders without exposing secrets.
- Updated the options flow to use selectors while normalizing numeric fields to
  integers and keeping existing validation rules and defaults intact.
- Runtime HTTP 403 responses now surface detailed messages without triggering
  reauthentication, keeping setup and update behavior aligned.
- Deduplicated HTTP error message extraction into a shared helper used by
  config validation and the runtime client to keep diagnostics consistent.
- Updated the options flow regression test to expect the new
  `invalid_forecast_days` error code for out-of-range values.
- Consolidated numeric options validation in the options flow through a shared
  helper to reduce duplication for interval and forecast day checks.
- Centralized the pollen client retry count into a shared `MAX_RETRIES`
  constant to simplify future tuning without touching request logic.
- Tightened error extraction typing to expect `aiohttp.ClientResponse` while
  guarding the import so environments without aiohttp can still run tests.
- Reduced debug log volume by summarizing coordinator refreshes and sensor
  creation details instead of logging full payloads.
- Reformatted the codebase with Black and Ruff to keep imports and styling
  consistent with repository standards.
- Expanded translation coverage tests to include section titles and service
  metadata keys, ensuring locales stay aligned with `en.json`.
- Coordinator Module Extraction: The PollenDataUpdateCoordinator class and its
  associated helper functions have been moved from sensor.py to a new,
  dedicated coordinator.py module. This significantly improves modularity and
  separation of concerns within the component.
- Removed optional HTTP Referer (website restriction) support to simplify configuration,
  as it is not suitable for server-side integrations (existing entries are
  migrated to remove legacy `http_referer` values).
- Documented the 1–24 update interval range in the README options list.

### Fixed
- Avoid pre-filling the API key field when the form is re-displayed after
  validation errors.
- Added a fallback error message when unexpected client exceptions are raised to
  avoid empty UpdateFailed errors in the UI.
- Fixed options flow to preserve the stored per-day sensor mode when no override
  is set in entry options, preventing unintended resets to "none".
- Sanitized update interval defaults in setup and options forms to clamp
  malformed stored values within supported bounds.
- Rejected update interval submissions above 24 hours to match selector limits.
- Sanitized setup and options defaults for forecast days and per-day sensor mode
  selectors to keep UI defaults within supported choices.
- Normalized invalid stored per-day sensor mode values in the options flow to
  avoid persisting unsupported selector choices.
- Simplified the per-day sensor mode fallback during options submission to reuse
  the normalized current mode and prevent regressions.
- Migrated per-day sensor mode to entry options when stored in entry data to
  prevent option resets after upgrades.
- Centralized per-day sensor mode normalization to avoid duplicate validation
  logic across migration and options handling.
- Normalized invalid stored per-day sensor mode values already stored in entry
  options during migration to keep options consistent.
- Versioned config entries to ensure the per-day sensor mode migration runs once
  and is not repeated on every restart.
- Ensured unversioned entries run the per-day sensor mode migration and that
  option presence is respected even when the stored value is None.
- Moved the optional API key section directly below the API key field in the
  setup flow for improved visibility.
- Hardened HTTP client timeout handling and normalized non-string per-day sensor
  mode values defensively.
- Added entry context to migration failure logs for easier debugging.
- Removed a mutable default from the API key options schema to avoid shared
  state across config flow instances.
- Normalized whitespace-only per-day sensor mode values and preserved fallback
  to entry data when options explicitly store None.
- Removed redundant timeout handling in the HTTP client error path.
- Fixed the force_update service to await coordinator refresh coroutines safely
  without passing None into asyncio.gather.
- Hardened parsing of update interval and forecast days to tolerate malformed
  stored values while keeping defaults intact.
- Hardened numeric parsing to handle non-finite values without crashing setup.
- Clamped update interval and forecast days in setup to supported ranges.
- Limited update interval to a maximum of 24 hours in setup and options.
- Clamped forecast day handling in sensor setup to the supported 1–5 range for
  consistent cleanup decisions.
- Avoided treating empty indexInfo objects as valid forecast indices.
- Added force_update service name/description for better UI discoverability.
- Ensured migrations clean up legacy keys even when entries are already at the
  target version.
- Always removed per-day sensor mode from entry data during migration to avoid
  duplicated settings.
- Corrected Chinese setup description punctuation in zh-Hans and zh-Hant.

## [1.8.6] - 2025-12-09
### Changed
- Parallelized the `force_update` service to refresh all entry coordinators concurrently
  and log per-entry failures without aborting other updates.
- Aligned `force_update` refresh result logging to the entries that spawned refresh
  tasks so errors are attributed correctly.
- Clarified tooling-versus-runtime Python guidance to keep integration code compatible
  with Home Assistant's Python 3.13 floor while tooling targets Python 3.14+.
- Added Home Assistant type hints for sensor setup and coordinator helpers while
  guarding imports so the lightweight test harness runs without the full Home
  Assistant package installed.
- Hardened tests by enforcing `requires-python` 3.14+, verifying sensor device
  metadata trims or defaults titles, strengthening the asyncio test hook and stubs,
  and stamping stub coordinators with placeholder `last_updated` values.
- Raised the minimum Home Assistant requirement to 2025.3.0 and finalized the
  integration version at 1.8.6.
- Simplified runtime validation by relying on config and options flows for coordinates
  and forecast ranges while keeping only a minimal guard for missing entries.
- Consolidated per-day cleanup coverage into a single parametrized test covering
  D+1/D+2 removal combinations without duplicating setup code.

## [1.8.5] - 2025-12-06
### Changed
- Sanitized map selector defaults and suggested values to drop invalid Home Assistant
  coordinates instead of pre-filling the map at (0,0) or an empty location, keeping setup
  reliable even when core location settings are missing.
- Normalized config entry titles and device translation placeholders to fall back to the
  default name when users supply blank or whitespace-only titles, preventing empty device
  labels in the UI.
- Cleared stale `error_message` placeholders when unexpected errors surface as `unknown`
  in the config flow to avoid misleading details in the setup form.
- Trimmed whitespace-only names in the ConfigEntry test stub to mirror runtime title handling
  and keep test behavior aligned with production.
- Avoided suggesting null map coordinates when Home Assistant has no valid location, keeping
  the selector empty until the user picks a point.
- Simplified user-facing connection errors during setup by removing raw HTTP status codes from
  the `error_message` placeholder while retaining detailed logging for debugging.
- Hardened the map selector defaults to validate Home Assistant coordinates and fall back to a
  safe entry title when core configuration values are missing or invalid, keeping setup usable
  in edge cases.
- Expanded the Home Assistant constant test stub with common config keys to improve isolation of
  sensor tests without altering runtime behavior.
- Fixed legacy coordinate validation to surface `invalid_coordinates` on the appropriate field
  (map `location` when present; base-level only for legacy lat/lon reauth forms), and aligned the
  longitude test stub with Home Assistant's invalid-type behavior. Unexpected validation errors
  now map to `unknown`.
- Simplified options-flow connectivity errors to use generic localized messages without the
  `error_message` placeholder, keeping detailed HTTP context limited to setup and
  reauthentication flows.
- Updated `invalid_coordinates` translations across all locales to reference selecting a valid
  location on the map instead of entering raw latitude/longitude values.
- Removed the unused entry-name constant and cleaned up import declarations to drop dead code
  without altering entity identifiers.
- Removed the unused `options.error.invalid_coordinates` translation key across all locales to
  keep translation strings aligned with the current options flow.
- Options flow descriptions now show the config entry title and unexpected validation errors map
  to the generic `unknown` message instead of implying connectivity failures.
- Switched the setup form to a map-based location selector that defaults to the Home Assistant
  location name and coordinates while validating latitude/longitude with Home Assistant helpers.
- Updated config-flow messaging and translations to reflect the new map selector and include richer
  connection and location validation errors.
- Added sanitized `error_message` placeholders to `cannot_connect` responses in the config and
  reauthentication flows so users see short reasons for HTTP, timeout, and malformed response
  failures without exposing secrets.
- Updated the remaining locale setup descriptions to reference selecting a location on the map
  instead of entering latitude and longitude manually.
- Replaced Home Assistant common translation placeholders with explicit labels across all locales
  so the custom integration strings render correctly in setup and options.
- Device names now include the config entry title (for example, "Home – Pollen Types") while
  keeping identifiers unchanged for existing entities.

### Added
- Expanded config flow tests to cover map selector input, coordinate edge cases, and connectivity
  failures while ensuring normalized coordinates are stored in entries.
- Regression coverage ensuring `error_message` is set when validation maps to `cannot_connect`,
  keeping the new placeholder behavior guarded.

## [1.8.4] - 2025-11-27
### Fixed
- Added a bounds check to the sensor test SequenceSession helper so exhausting the
  fake response list raises a clear AssertionError instead of an IndexError.
- Added metadata consistency tests to keep the package name/version aligned with
  the manifest and catch missing fields early in CI.
- Corrected the manifest JSON formatting so metadata parses cleanly without
  trailing separators.

## [1.8.3] - 2025-11-24
### Fixed
- Stop logging coordinate values through the invalid-coordinate exception message in the config
  flow; messages are now static and fully redacted.
- Redacted raw coordinates from the "Unique ID setup failed" error log in the config flow to
  strictly align with the integration's privacy standards.
- Stop logging raw latitude/longitude in config-flow coordinate warnings; values are now redacted
  to better align with the integration's privacy guarantees.
- Keep the approximate diagnostics location visible by renaming rounded coordinates to dedicated
  keys and reducing precision to a single decimal place for better privacy.

### Changed
- Added an approximate, rounded location to diagnostics so support can review rough geography
  without exposing precise coordinates while keeping exact values redacted.
- Moved the `force_update` service name and description into translation files and added English and
  Spanish entries to improve internationalization.
- Synced the manifest version with the release notes to prepare the stable 1.8.3 release.

## [1.8.2] - 2025-11-15
### Fixed
- Detect config entries missing the API key during sensor setup and raise
  `ConfigEntryAuthFailed` immediately so Home Assistant prompts for
  reauthentication instead of crashing with `KeyError`.
- Let `ConfigEntryAuthFailed` escape the setup wrapper so Home Assistant immediately prompts for
  reauthentication when the forwarded sensor platform reports invalid credentials.
- Validate latitude/longitude inside the config-flow error handling so invalid coordinates surface a
  localized `invalid_coordinates` error instead of crashing the form.
- Enforce geographic range limits (±90°, ±180°) on latitude/longitude during validation so
  impossible coordinates are rejected before hitting the API.
- Restrict the Date sensor's ISO parsing handler to `ValueError`/`TypeError` so unexpected issues
  propagate while malformed payloads still log a clear error.
- Config-flow credential validation now evaluates the HTTP status before decoding the body, avoiding
  large/binary logging on failures and ensuring missing `dailyInfo` is handled as a clean
  `cannot_connect` error.

### Added
- Regression tests validating the setup wrapper propagates authentication failures while still
  wrapping unexpected exceptions in `ConfigEntryNotReady`.
- Config-flow regression coverage ensuring non-numeric coordinates are rejected with the new
  translation-aware error key, which is localized across every language file.
- Added regression coverage for out-of-range coordinates to keep the validation logic honest when
  latitude/longitude exceed physical limits.

### Changed
- Removed unused reauthentication step strings so locales only maintain the confirmation form that
  users interact with during credential refreshes.
- Simplified the pollen-type metadata fallback helper by relying on closure variables, improving
  readability without changing behavior.
- Streamlined the pollen-type metadata lookup to scan each forecast day once, reducing branching and
  keeping the fallback path easier to follow.

## [1.8.1] - 2025-11-12
### Added
- Allow configuring a friendly entry name during setup so new installations appear with personalized
  titles out of the box.

### Changed
- Localized the entry-name field across every supported language to keep the setup form consistent
  worldwide.

## [1.8.0] - 2025-11-11
### Fixed
- Prevent completing setup with empty pollen data by raising `ConfigEntryNotReady` until the API
  includes daily information, ensuring entities populate correctly.
- Rebuild pollen type metadata from future forecast days when today lacks `dailyInfo`, keeping
  sensors classified as `source="type"` with their forecast attributes.
- Treat 403 authentication failures from the Google Pollen API as `ConfigEntryAuthFailed` so Home
  Assistant immediately prompts for re-authentication instead of leaving the entry broken.
- Prevent crashes while redacting API keys when providers return non-UTF-8 payloads by decoding
  bytes with replacement before sanitizing logs.
- Restore the re-authentication reload path by updating entries and reloading them separately,
  avoiding AttributeError from the previous helper call.
- Surface canonical BCP-47 validation errors with localized messaging instead of raw exception text,
  covering every translation file.
- Ensure stale D+1/D+2 entities are actually removed by awaiting entity-registry cleanup before
  finishing setup adjustments.
- Localize the reauthentication confirmation form so translated titles and descriptions appear when
  refreshing credentials.

### Added
- Regression tests covering single-day and multi-day API payload shaping to ensure pollen type
  sensors retain forecast metadata when only future indices are available.
- Regression coverage for plant forecast attributes so plant sensors continue to expose trend, peak,
  and per-day values.

### Changed
- Unique ID assignment now logs a redacted stack trace and aborts setup on unexpected failures while
  still handling normal duplicate locations gracefully.
- Validation timeout aligns with the coordinator ceiling (`ClientTimeout(total=10)`) so probing the
  API cannot hang longer than runtime refreshes.
- Added a dedicated re-authentication step that reuses validation logic, only requests the API key,
  and reloads the entry automatically once credentials are refreshed.
- Centralized API-key redaction into a shared helper reused by the config flow, coordinator, and
  diagnostics for consistent logging hygiene.
- Continuous-integration workflows now install the latest Black and Ruff releases to inherit
  upstream bug fixes without manual updates.

## [1.7.18] - 2025-09-11
### Security
- **GitHub Actions (least privilege):** add explicit `permissions: { contents: read }` to `lint.yml`
  to satisfy CodeQL’s `actions/missing-workflow-permissions`.
- Stop logging raw request parameters (coordinates/key) in `sensor.py` and `config_flow.py`. Debug
  logs now include only non-sensitive metadata (`days`, `lang_set`). Fixes CodeQL “clear-text
  logging of sensitive information”.


## [1.7.17] - 2025-09-10
### Changed
- **Code Refinement**: Improved readability of a filter in the diagnostics module. No functional
  change.
- **Services**: Added a `name` to the `force_update` service for a clearer presentation in the
  Developer Tools UI.

## [1.7.16] - 2025-09-09
### Fixed
- Color parsing: treat empty or channel-less `indexInfo.color` as **absent** instead of `#000000`.
  Prevents misleading black when the API omits color.

## [1.7.15] - 2025-09-09
### Fixed
- **Diagnostics**: Use `DEFAULT_FORECAST_DAYS` instead of a hard-coded fallback to avoid drift when
  defaults change.
### Changed
- **Diagnostics**: Added `days` to `forecast_summary.type` (already present for `plant`) for
  structural symmetry and easier troubleshooting.
- **Sensors**: Enabled `_attr_has_entity_name = True` for `PollenSensor` so Home Assistant composes
  names as “Device • Entity” (modern UI pattern). No impact on `entity_id`/`unique_id` or device
  grouping.
- **Manifest**: Bump version to `1.7.15` and add `integration_type: "service"` for clearer
  classification in Home Assistant.

## [1.7.14] - 2025-09-09
### Fixed
- i18n wording consistency: CA, PT-BR, PL, RU, IT, NB.
  - Catalan: typographic apostrophes in “l’interval / l’idioma”.
  - pt-BR: “chave da API do Google”.
  - Polish: “odpowiedzi API” + natural title.
  - Russian: “Это местоположение...” for “location”.
  - Italian: “Opzioni dei sensori...” and “Informazioni sul polline”.
  - Norwegian Bokmål: “Dette stedet...”.

## [1.7.13] - 2025-09-09
### Fixed
- i18n wording/consistency: CA, ES, DE, FR, NL, RU, UK, PT-PT.
  - Natural titles and API phrasing (e.g., “response of the API”).
  - Removed hidden soft hyphen in Dutch device name (“Pollentypen”).

## [1.7.12] - 2025-09-07
### Added
- Translations: **sv**, **cs**, **pt-BR**, **da**, **nb**, **pt-PT**, **ro**, **fi**, **hu**,
  **zh-Hant**.
### Changed
- No functional changes; translation keys match `en.json`.

## [1.7.11] - 2025-09-06
### Added
- Translations: **Dutch (nl)** and **Chinese (Simplified, zh-Hans)**.

## [1.7.10] - 2025-09-06
### Changed
- Service `pollenlevels.force_update`: added `vol.Schema({})` to enforce an empty payload and
  provide clearer validation errors. No functional impact for valid calls.

## [1.7.9] - 2025-09-06
### Fixed
- **Date sensor**: Return a `datetime.date` object for `device_class: date` (was
  a string). Ensures correct UI formatting and automation compatibility.

## [1.7.8] - 2025-09-05
### Changed
- **Date sensor**: Set `device_class: date` so Home Assistant treats the value
  as a calendar date (UI semantics/formatting). No functional impact.
- > Note: 1.7.8 set `device_class: date` but still returned a string. This was
  corrected in 1.7.9 to return a proper `date` object.

## [1.7.7] - 2025-09-05
### Changed
- **Performance/cleanup**: Precompute static attributes for metadata sensors:
  - Set `_attr_unique_id` and `_attr_icon` in `RegionSensor`, `DateSensor`, and
    `LastUpdatedSensor`.
  - Set `_attr_device_info` once in `_BaseMetaSensor`.
  - Also set `_attr_unique_id` in `PollenSensor` for consistency.
  These changes avoid repeated property calls and align with modern HA entity
  patterns. No functional impact.

## [1.7.6] - 2025-09-05
### Changed
- **UI polish**: Mark **Region** and **Date** sensors as `diagnostic` to better reflect their
  metadata nature.
- **Display**: Add `suggested_display_precision: 0` to pollen sensors so values are shown as
  integers (this does not affect statistics or storage).

## [1.7.5] - 2025-09-04
### Changed
- **Sensors**: Migrate to `SensorEntity` and use `native_value` across all sensors for better
  alignment with modern HA patterns.
- **Statistics**: Set `state_class: measurement` on main pollen sensors to enable long-term
  statistics.
- **Last Updated**: Switch to `device_class: timestamp` and return a `datetime` object so the
  frontend formats it automatically.

## [1.7.4] - 2025-09-04
### Fixed
- **Config Flow**: avoid double-consuming the HTTP body during API validation (switched to single
  read + `json.loads`). Prevents sporadic validation failures with `cannot_connect`.

## [1.7.3] - 2025-09-04
### Changed
- **Sensors**: Hide forecast-related attributes (`forecast`, `tomorrow_*`, `d2_*`, `trend`,
  `expected_peak`) when **Forecast days = 1** to keep entities clean and concise.
- If you referenced `tomorrow_has_index` in templates with `forecast_days=1`, the attribute is now
  absent instead of `false`.

## [1.7.2] - 2025-09-01
### Fixed
- **Diagnostics**: redact `location.latitude`/`location.longitude` inside the request example to
  avoid leaking coordinates in exports.

## [1.7.1] - 2025-09-01
### Changed
- Internal refactor: centralize forecast attribute building for TYPES & PLANTS into a single helper
  to reduce duplication and ensure parity.
- Logging: add a top-level INFO when `pollenlevels.force_update` is invoked.
- No behavior changes; entities, attributes, and options remain identical.

## [1.7.0] - 2025-08-31
### Fixed
- TYPE per-day sensors (D+1/D+2) now use the **correct day's** `inSeason` and `advice` instead of
  inheriting today's values.
### Added
- **Plant forecast (attributes only):** plant sensors now include `forecast`, `tomorrow_*`, `d2_*`,
  `trend`, and `expected_peak`, mirroring TYPE sensors.
### Changed
- No new plant entities are created; forecast is available via attributes to keep entity count low.

## [1.6.5] - 2025-08-26
### Fixed
- Timeouts: catch built-in **`TimeoutError`** in Config Flow and Coordinator.
  On Python 3.14 this also covers `asyncio.TimeoutError`, so listing both is
  unnecessary (and auto-removed by ruff/pyupgrade).
- Added missing `options.error` translations across all locales so **Options Flow** errors display
  localized.
- **Security**: Config Flow now sanitizes exception messages (including connection/timeout errors)
  to avoid leaking the API key in logs; explicit handling of `TimeoutError` returns a clean
  `cannot_connect`.
- **Parsers**: Skip `plantInfo` entries without `code` to prevent unstable keys (`plants_`) and
  silent overwrites.
- **Defensive access**: Use safe dictionary access in sensor properties to avoid rare `KeyError`
  during concurrent refreshes.
- **Localization**: Added `config.abort.already_configured` in all locales to localize the
  duplicate-location abort reason.
### Changed
- Improved wording for `create_forecast_sensors` across all locales:
  - Field label now clarifies it’s the **range** for per-day TYPE sensors.
  - Step description explains each choice with plain language:
    - **Only today (none)**, **Through tomorrow (D+1)**,
      **Through day after tomorrow (D+2)** (and local equivalents).
### Changed
- Minimal safe backoff in coordinator: single retry on transient failures (**TimeoutError**,
  `aiohttp.ClientError`, `5xx`).
  For **429**, honor numeric `Retry-After` seconds (capped at **5s**) or fall
  back to ~**2s** plus small jitter.

## [1.6.4] - 2025-08-22
### Fixed
- **Config Flow validation timeout**: Added `ClientTimeout(total=15)` to prevent UI hangs if the
  provider stalls.
- **Coordinator hardening**: Sanitized exception messages and logs to avoid accidental API key
  leakage; explicit `ClientTimeout(total=10)` on fetch.
### Added
- **Diagnostics**: New `diagnostics.py` with secret redaction (API key and location) and coordinator
  snapshot.

## [1.6.3] - 2025-08-22
### Fixed
- Language validation now accepts common **BCP-47** forms (e.g., `zh-Hant-TW`, `es-419`) and relies
  on the API’s **closest-match** fallback when a sub-locale is unavailable.
- **Language normalization**: both Setup and Options now **persist the trimmed language** (e.g., `"
  es "` → `"es"`), and the coordinator **omits** `languageCode` if empty after normalization.
- **Entity cleanup**: remove stale per-day TYPE sensors `(D+1)/(D+2)` from the **Entity Registry**
  on entry setup when options no longer request them or `forecast_days` is insufficient. Prevents
  “Unavailable” leftovers after Options → Reload.
- **Options validation**: show a **field-level** error for `forecast_days` when the chosen value is
  incoherent, instead of a generic base error.
- **Config step parity**: initial setup now allows an **empty** `language_code` (same as Options).
  When empty, validation is skipped and `languageCode` is not sent to the API during the probe.
### Changed
- **Icons (plants)**: normalize `type` to uppercase to map icons consistently.
- **Translations**: minor wording fixes in **CA** and **IT** titles.

## [1.6.2] - 2025-08-14
### Changed
- **Options Flow**: unify D+1 / D+2 toggles into a single selector `create_forecast_sensors` with
  values `none` (default), `D+1`, `D+1+2`.
- Validation ensures `forecast_days` covers the selected per-day sensors.  
- Updated translations (EN/ES/CA/DE/FR/IT/PL/RU/UK).  

## [1.6.0] - 2025-08-14
### Added
- Multi-day forecast for pollen **TYPES** (GRASS/TREE/WEED):  
  - `forecast` attribute with entries (`offset`, `date`, `has_index`, `value`, `category`,
    `description`, `color_*`).
  - Convenience: `tomorrow_*` and `d2_*`  
  - Derived: `trend` and `expected_peak`  
  - **Optional** per-day TYPE sensors for **(D+1)** and **(D+2)**.  

### Changed
- Plant forecasts remain current-day only in 1.6.0. Future expansion planned.  

## [1.5.5] - 2025-08-11
### Changed
- **button-card example**: fixed JavaScript snippets to access entity state correctly and use proper
  `color` property.
- Clarified native vs. custom color handling in README.
- No code changes; documentation-only release.

## [1.5.4] - 2025-08-10
### Fixed
- **Color extraction**: `color_hex` is now always produced even if the API omits channels. Missing
  channels default to `0`. Supports floats (`0..1`) and integers (`0..255`).

### Added
- Attributes for better Lovelace integration:  
  - `color_rgb`: `[R, G, B]` integers (0–255).  
  - `color_raw`: original API color dict.  

### Changed
- Updated UI examples:  
  - Removed invalid `template` card.  
  - Clarified Markdown limitations with inline CSS.  
  - Added working examples for **Mushroom** and **button-card**.  
  - Kept native **Entities**, **Tile + Template Sensor**, and **Gauge**.  

## [1.5.3] - 2025-08-09
### Added
- **Type sensors**: new attributes `inSeason`, `advice` (health recommendations), and `color_hex`.  
- **Plant sensors**: new attributes `advice`, `color_hex`, `code`, `picture`, `picture_closeup`.  

## [1.5.2] - 2025-08-09
### Added
- Full localization of Options Flow strings in 9 languages (EN, ES, CA, DE, FR, IT, PL, RU, UK).  

## [1.5.1] - 2025-08-08
### Added
- **Index description attribute**: All sensors expose `description` (UPI index info).  

## [1.5.0] - 2025-08-08
### Added
- **Options Flow**: change `update_interval` and `language_code` without reinstalling.  
- **Duplicate prevention**: entries uniquely identified by `(latitude, longitude)`.  

### Changed
- Options reload integration automatically after saving.  

## [1.4] - 2025-06-21
### Changed
- Core sensors **Region**, **Date**, **Last Updated** now use `translation_key` for localization.  
- No more hard-coded names: entities are translated automatically across all supported languages.  

## [1.3.8.3] - 2025-06-21
### Added
- Multi-language support for device and entity names (EN, ES, CA, DE, FR, IT, PL, RU, UK).  

## [1.3.8.2] - 2025-06-21
### Fixed
- Moved **Last Updated** sensor to Diagnostics category.  
- Reused HA HTTP session in coordinator.  
- `async_refresh()` used in `force_update`.  

## [1.3.8] - 2025-06-16
### Added
- **pollenlevels.force_update** service.  
- **Last Updated** sensor with timestamp of last fetch.  

## [1.3.7.1] - 2025-05-29
### Added
- New **plant sensor attribute**: `cross_reaction`.  

### Fixed
- Critical syntax error in `config_flow.py`.  
- Improved language validation error handling and logging.  

## [1.3.6] - 2025-05-29
### Fixed
- Translation key placement error (`empty` moved to `error` section).  
- Regex updated to support 3-letter codes (`cmn`) and case-insensitive matching.  

## [1.3.5] - 2025-05-27
### Added
- New **Region** and **Date** metadata sensors.  

### Fixed
- Restored config flow UI compatibility by moving language validation outside schema.  

## [1.3.0] - 2025-05-22
### Added
- Optional `language_code` field in config.  
- Split sensors into **Pollen Types** and **Plants** devices.  
- Icons assigned to pollen types and plants.  
- Plant sensors expose extra attributes (`inSeason`, `type`, `family`, `season`).  

### Changed
- **Reinstall required**: entities must be removed and integration re-added due to device
  regrouping.

## [1.2.0] - 2025-05-20
### Added
- Integration now appears in HA Config → Integrations.

## [1.0.0] - 2025-05-19
### Added
- Initial release with dynamic sensors from `plantInfo`.
