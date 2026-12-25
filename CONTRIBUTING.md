# Contributing

## Home Assistant upstream alignment and project direction

Pollen Levels is maintained in this repository as a Home Assistant custom
integration distributed through Marketplace on Home Assistant 2026.11+. The current Home Assistant developer
documentation and Integration Quality Scale remain useful upstream quality
references when they improve supported Marketplace behavior:

- [Contributing an integration to Core](https://developers.home-assistant.io/docs/core/integration/contributing_to_core/)
- [Integration Quality Scale](https://developers.home-assistant.io/docs/core/integration-quality-scale/)
- [Full config-flow test coverage](https://developers.home-assistant.io/docs/core/integration-quality-scale/rules/config-flow-test-coverage/)
- [Above 95% test coverage](https://developers.home-assistant.io/docs/core/integration-quality-scale/rules/test-coverage/)

This repository is **not** a staging tree for a future Home Assistant Core
submission. If a future Google Pollen integration for Home Assistant Core is
pursued, it will be designed in a separate clean project/repository against the
then-current upstream requirements. Knowledge, evidence, behavioral lessons, and
useful test ideas from Pollen Levels may be reused there, but its code, storage
architecture, IDs, migrations, entity contracts, helper layout, or HACS
compatibility should not be assumed to transfer directly.

For this repository:

- `config_flow.py` must reach literal 100% statement coverage, including error
  recovery and all supported user, reauth, reconfigure, subentry, and options
  behavior;
- every non-migration integration module must be strictly above 95% statement
  coverage, measured per module rather than only as a repository-wide total;
- `migration.py` is measured and reported but is not subject to the percentage
  coverage gate; migration tests should be driven by demonstrated behavior and
  identity risk rather than percentage padding;
- tests should protect real behavior, identity, privacy, lifecycle, retry, and
  failure semantics rather than merely execute lines to improve a percentage;
- code proven unreachable on supported Home Assistant should be reviewed for a
  dedicated cleanup/refactor rather than covered by artificial tests or silently
  excluded from the target;
- supported public Home Assistant APIs, async patterns, typing conventions, and
  Home Assistant harness tests are preferred whenever they improve the supported
  Marketplace custom integration.

Do not reshape the current Marketplace runtime architecture, migration behavior, IDs,
compatibility helpers, translations, packaging, public contracts, or API-client
layout solely to satisfy hypothetical future Core submission requirements. Such
changes require an independent benefit or requirement for Pollen Levels itself.
Core-specific findings and upstream conventions remain useful learning material,
but they do not create backlog work for this repository unless a focused issue
explicitly reframes them as Marketplace work.

## Development environment

- Home Assistant 2026.11 requires Python >=3.14.2. Use the exact patch in
  `.python-version` for local development and CI parity. The project metadata
  remains `requires-python = ">=3.14"`, but the locked Home Assistant test
  environment is constrained to Python 3.14.2+; do not infer runtime support for
  earlier Python 3.14 patch releases.
- Development and test validation are supported on Linux and Linux containers.
  On Windows, use WSL2 and run the Linux commands from within WSL2; native
  Windows Python/pytest is not part of the project validation contract. This
  applies only to repository development and testing, not to the integration's
  Home Assistant runtime compatibility.
- `[tool.uv].required-version` is the sole uv executable source. Bootstrap that
  exact uv, then use the committed lock: `uv lock --check`,
  `uv sync --locked --only-group lint`, and
  `uv sync --locked --only-group test`.
- The `uv-sha256` comment beside `required-version` pins the official Linux GNU
  amd64 archive for CI jobs using the current checkout. Renovate updates the
  version and digest together. When reviewing an update, compare the digest
  with the official release asset. Release validation follows the selected
  snapshot's tooling, as described in [RELEASING.md](RELEASING.md).
- Ruff handles linting, import ordering, and formatting through the exact `lint`
  dependency group. Run `uv run --locked --no-sync ruff check .` and
  `uv run --locked --no-sync ruff format --check .`.
- Direct validation dependencies are exact and Renovate proposes reviewed
  updates after a 72-hour release age. Home Assistant harness compatibility pins
  (`pytest-homeassistant`, `homeassistant`, `pytest`, and
  `pytest-asyncio`) are intentionally owner-managed and excluded from Renovate;
  review and update them together in a dedicated owner-reviewed compatibility
  change. `uv.lock` maintenance is reviewed weekly.
- Non-versioned GitHub Actions digest updates use a separate Renovate group.
  The 72-hour age check remains enabled; missing timestamps are tolerated only
  for the `github-digest` datasource because Renovate can lose them in the
  branch status check. Before merging, independently verify the exact upstream
  commit is at least 72 hours old, review the diff, and require green current-head
  CI. If the timestamp cannot be verified, do not merge. No automerge.
- Required CI is locked and reproducible. The daily latest-Home-Assistant canary
  is fresh-resolving and advisory: it tests the latest supported official HA/
  pytest pair, without modifying committed pins. The 2026.11.0 floor is
  tested in an independent, hash-locked full suite even when the locked pair
  matches the floor. The nightly updater proposes reviewed PRs without
  auto-merging.
- Tooling targets Python 3.14 with line length 88, and Ruff preview formatting is
  disabled.
- The translation source of truth is
  `custom_components/pollenlevels/translations/en.json`. Keep every other locale
  file in sync with it.
- Do not add or rely on a `strings.json` file; translation updates should flow
  from `en.json` to the other language files.
- Do not introduce `%key:` translation references in this custom repository.
- Preserve the existing coordinator-driven architecture and avoid introducing
  blocking I/O in the event loop.
- Tests use pytest plus official `pytest-homeassistant` for scenarios
  that exercise Home Assistant's real integration surface, such as config flows,
  subentries, setup/unload, platform registration, services, diagnostics,
  Repairs, registries, and migrations. Prefer focused unit tests for pure
  parsing, API client behavior, redaction helpers, malformed payloads, and
  targeted failure injection.
- Before submitting changes, run:
  - `uv lock --check`
  - `uv sync --locked --only-group lint`
  - `uv run --locked --no-sync ruff check .`
  - `uv run --locked --no-sync ruff format --check .`
  - `uv sync --locked --only-group test`
  - `PYTHONPATH=. uv run --locked --no-sync python -m pytest -q`

## Releases

Release preparation is restricted to maintainers. See
[`RELEASING.md`](RELEASING.md) for the version, validation, draft-release,
publication, and post-release verification process. Contributors must not
manually create tags or releases as part of a normal pull request.

## Refreshing the reviewed HA test baseline

The daily HA test baseline updater can be dispatched on `main` with `publish=true` to refresh an open bot-owned PR, preserving its PR number. New proposals use `automation/ha-test-baseline`; a newly eligible candidate can replace an older proposal on that branch. Finish an existing version-specific legacy PR before switching candidates; its same-candidate refresh remains supported. The updater regenerates and validates from current `main`, uses a lease for the verified remote head, preserves a current identical candidate, and refuses unexpected or manually changed branches and multiple open proposals. A previously closed unmerged candidate is not silently recreated; a retained permanent ref is reusable only when a closed bot PR records that exact head. `publish=false` never changes PRs or refs. After a new head is published, select **Approve workflows to run** in the PR merge box if required by GitHub for `GITHUB_TOKEN`-created or updated PRs; close/reopen only as a fallback if required runs are absent. Verify all required checks against the current head before merge. No automerge or additional credentials.
