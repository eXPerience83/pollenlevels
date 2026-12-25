<p align="center">
  <img src="https://raw.githubusercontent.com/home-assistant/brands/master/custom_integrations/pollenlevels/icon.png" alt="Pollen Levels logo" width="140"/>
</p>

# 🌼 Pollen Levels Integration for Home Assistant

**Monitor current and forecast pollen levels** from the Google Maps Pollen API directly in Home Assistant.  
Track **grass**, **tree**, and **weed** pollen, regional plant species, daily summaries, and up to **5 days of forecast data** across multiple locations.

[![GitHub Release](https://img.shields.io/github/v/release/eXPerience83/pollenlevels)](https://github.com/eXPerience83/pollenlevels/releases)
[![Latest Home Assistant Compatibility](https://github.com/eXPerience83/pollenlevels/actions/workflows/ha-compatibility-canary.yml/badge.svg?branch=main)](https://github.com/eXPerience83/pollenlevels/actions/workflows/ha-compatibility-canary.yml)
[![hassfest validation](https://github.com/eXPerience83/pollenlevels/actions/workflows/hassfest.yml/badge.svg)](https://github.com/eXPerience83/pollenlevels/actions/workflows/hassfest.yml)
[![Marketplace validation (HACS action)](https://github.com/eXPerience83/pollenlevels/actions/workflows/validate.yml/badge.svg)](https://github.com/eXPerience83/pollenlevels/actions/workflows/validate.yml)
[![Marketplace catalog](https://img.shields.io/badge/Marketplace-Community%20Catalog-blue.svg)](https://github.com/hacs/default/blob/master/integration)
[![License](https://img.shields.io/github/license/eXPerience83/pollenlevels?logo=github)](LICENSE)

[Installation](#installation) · [Configuration](#configuration) · [FAQ](FAQ.md) · [Terms](TERMS.md) · [Privacy](PRIVACY.md)

[![Open Pollen Levels in your Home Assistant Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=eXPerience83&repository=pollenlevels&category=integration)

## Features

- Pollen type and plant sensors for each configured location, based on the data Google returns.
- Five-day forecasts on the base sensors, daily summaries and a **Last Updated** sensor.
- Localized Home Assistant UI and a configurable API response language.
- Scheduled polling, a per-location **Update now** button and a global refresh action.

## Requirements

- The current release line requires Home Assistant **2026.11.0 or newer** and uses the built-in Marketplace.
- Earlier Home Assistant versions **2026.5–2026.10** can use [Pollen Levels 4.0.3](https://github.com/eXPerience83/pollenlevels/releases/tag/v4.0.3) through HACS. Upgrade older Home Assistant installations to at least 2026.5 before installing 4.0.3.
- A Google Cloud project with billing enabled and a key restricted to the **Maps Pollen API**.

Billing must be enabled even within the applicable free allowance. Budget
alerts do **not** stop usage or charges. See the [FAQ](FAQ.md) for quotas and
billing safeguards. Check [GitHub Releases](https://github.com/eXPerience83/pollenlevels/releases)
for published builds. Changes on `main` may be unpublished.

## Installation

### Home Assistant 2026.11+ (Marketplace)

1. Open **Settings → Marketplace** and search for **Pollen Levels**, or use the Marketplace badge above.
2. Select **Install** and review the community-integration notice and the selected release version.
3. If the repository is not listed, select **Add from link**, enter `https://github.com/eXPerience83/pollenlevels`, then install it. Adding a custom repository requires connecting GitHub; catalog installation does not.
4. When Home Assistant offers the integration setup flow, configure it. Otherwise open **Settings → Devices & services → Add integration → Pollen Levels**.
5. Restart Home Assistant when prompted after an integration **update**.

Marketplace normally offers the current stable release. Check its release notes before upgrading an existing installation.

### Existing HACS installations

Home Assistant 2026.11 migrates supported HACS integrations, custom repositories, and update entities into Marketplace automatically. **Do not uninstall and reinstall Pollen Levels just to migrate**: preserve configuration entries, entities, history, and automations. See the [official Marketplace migration guide](https://www.home-assistant.io/integrations/marketplace). Before updating, read [Updating and migration](#updating-and-migration).

## Configuration

1. Open **Settings → Devices & services → Add integration → Pollen Levels**.
2. Enter your **Google API key**, a **location name** and its **map location**, then choose an optional update interval and API language.
3. To add more locations with the **same API key**, open the existing Pollen Levels parent entry and **add a location**. Do not create another parent entry with the same key.
4. To change a location name/coordinates, reconfigure that location. Use the parent's **Configure** action for the shared polling interval and API language.

Each location gets its own pollen sensors and **Update now** button. By default Pollen Levels refreshes every **6 hours**, with an adjustable interval of **1–24 hours**. The forecast request is fixed at five days. Use `pollenlevels.force_update` for a manual refresh of all loaded active locations.

### Getting a Google API key

You need a valid Google Cloud API key with access to the **Maps Pollen API**.

1. **Open** the [Google Cloud Console](https://console.cloud.google.com/).  
2. **Create or select** a project and **enable billing** for it.  
3. Go to **APIs & Services → Library** and **enable** the  
   **[Maps Pollen API](https://console.cloud.google.com/apis/library/pollen.googleapis.com)**.  
4. Go to **APIs & Services → Credentials → Create credentials → API key**.  
5. **Restrict your key** (recommended):  
   - **API restrictions** → **Restrict key** → select **Maps Pollen API** only.  
   - **Application restrictions** (optional):
     - For a stable outbound IP, select **IP addresses** and allow the public
       source IP seen by Google (after your router/VPN/NAT), **not** a private
       Home Assistant address such as `192.168.x.x`.
     - If your public outbound IP changes, IP restrictions can cause 403
       errors. If you cannot maintain the allowed IP, leave the application
       restriction unset, keep the **Maps Pollen API** restriction, and
       monitor usage and quotas.
6. **Copy** the key and paste it in the integration setup.

The setup form also links directly to the Google documentation for obtaining
an API key and best-practice restrictions.

See the [FAQ](FAQ.md) for rate limits and ways to control API usage and billing.

HTTP referrer (website) restrictions are intended for browser-based apps and
are not supported by this integration.

#### Troubleshooting 403 errors

403 responses during setup or updates include the API’s reason (when
available). They often indicate billing is disabled, the Pollen API is not
enabled, or the key's allowed public outbound IP does not match the
source of your Home Assistant requests.

## Entities and forecasts

Pollen type, plant and regional metadata sensors are grouped per location.
The current-day summaries show plants in season, the highest pollen risk and
the top pollen types. Forecasts are exposed on the base sensors through
`forecast`, `tomorrow_*`, `d2_*`, `trend` and `expected_peak`.

See the [daily summary fields](FAQ.md#daily-summary-sensors) and
[dashboard examples](FAQ.md#dashboard-examples) for templates, colors and
compatible custom cards.

## Updating and migration

**Make a complete, recoverable Home Assistant backup before updating.**
Include configuration entries, `.storage`, the Device and Entity Registries,
and Recorder. Back up external Recorder separately.

Update in place and let Marketplace migrate an existing HACS installation.
After restart, verify locations, entity IDs, dashboards, automations, Recorder
history and long-term statistics. **File replacement is not a supported
downgrade after stored migrations.** Restore a matching pre-upgrade backup
if recovery is needed.

See the [upgrade and recovery guide](PREPARATION_5.0.md) and [historical
migration FAQ](FAQ.md#12-how-does-pollen-levels-migrate-legacy-2x-entries)
for details. The [changelog](CHANGELOG.md) covers version-specific changes.

### Upgrading to 4.0.0: long-term statistics restored

Eligible sensors can continue under the same entity and statistic identity.
Statistics manually deleted after upgrading to 3.1.0 cannot be reconstructed
automatically. See [Recorder and statistics](FAQ.md#15-how-are-pollen-data-recorder-history-and-long-term-statistics-retained)
for retention details.

## Known limitations

Entity availability depends on the plant and pollen type codes returned for
your location. A reload may be required to discover newly returned plant
codes. Google may return the closest available API translation. See the
[FAQ](FAQ.md) for forecast, availability and troubleshooting details.

## 🔒 Security & Privacy

- Your **API key** is saved in Home Assistant's local config-entry storage. Protect your Home Assistant configuration and backups, which may contain this key.  
- **We never log your API key.** As a safety net, if it ever appears in an error message, it is **redacted** as `***`.  
- **We do not log request parameters** (coordinates). Debug logs only include non-sensitive metadata (e.g., forecast days and whether a language is set).  
- Diagnostics include redacted daily, registry, and runtime summaries to help
  troubleshoot the integration without exposing API keys or exact coordinates.
  Approximate coordinates are rounded to 1 decimal for support purposes.
  Diagnostics may also include Home Assistant internal config entry and location
  subentry identifiers (`entry_id`, `subentry_id`). These are not credentials, but
  you should still review diagnostics before posting them publicly.
- Avoid sharing full debug logs publicly; review them for sensitive information before posting.
- Never share real Google API keys publicly, and do not paste full Google Pollen
  API URLs containing `key=...` into public issues. If a key was exposed,
  rotate it in Google Cloud Console and restrict it to the **Maps Pollen API**;
  add a public outbound IP restriction only if it fits your network.

Requests go directly from your Home Assistant instance to the Google Maps Pollen
API. The project maintainer does not operate a data-collection backend; Google
processes request data under its own privacy policy. See [PRIVACY.md](PRIVACY.md)
for details.

Live forecast attributes remain available to dashboards, templates, automations,
and compatible custom cards. Pollen Levels excludes `forecast`, `tomorrow_*`,
`d2_*`, `trend`, and `expected_peak` from Home Assistant Recorder persistence,
while current states and non-excluded attributes remain subject to your Recorder
configuration. Its own stale Pollen API coordinator snapshot has a fixed 24-hour
runtime cache lifetime. Recorder history and Home Assistant-generated long-term
statistics are separate local storage layers; see [PRIVACY.md](PRIVACY.md) for
details.

## ❤️ Support the project

If this integration helps you, consider supporting development:

[![Ko-fi](https://img.shields.io/badge/Ko%E2%80%91fi-Support%20this%20project-ff5e5b?logo=ko-fi&logoColor=white)](https://ko-fi.com/experience83)
[![PayPal](https://img.shields.io/badge/PayPal-Donate-blue?logo=paypal)](https://paypal.me/eXPerience83)

For recurring questions start with the [FAQ](FAQ.md). Report reproducible
problems with sanitized information in [GitHub Issues](https://github.com/eXPerience83/pollenlevels/issues).
For maintainer guidance see [Contributing](CONTRIBUTING.md) and [Releasing](RELEASING.md).

## 📜 License

MIT © 2025 [eXPerience83](LICENSE)

## Data source, attribution, and terms

Google Maps — Source: Includes pollen data from Google

Pollen Levels uses the [Google Maps Pollen API](https://developers.google.com/maps/documentation/pollen)
and follows the [Pollen API policies and attribution](https://developers.google.com/maps/documentation/pollen/policies)
guidance. Use of Google Maps features and content is subject to Google's
applicable terms and privacy policy. See [TERMS.md](TERMS.md) and
[PRIVACY.md](PRIVACY.md).
