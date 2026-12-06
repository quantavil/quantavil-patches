<div align="center">

# Quantavil Patches

**A growing collection of [Morphe](https://morphe.software) patches for Android apps. One bundle, one source to add, one folder per app.**

<a href="#supported-apps"><img src="assets/chatgpt.png" width="72" alt="ChatGPT"></a>

[![Add to Morphe](add-to-morphe.svg)](https://morphe.software/add-source?github=quantavil/quantavil-patches)

[![Release](https://img.shields.io/github/v/release/quantavil/quantavil-patches?style=flat-square)](https://github.com/quantavil/quantavil-patches/releases/latest)
[![Build](https://img.shields.io/github/actions/workflow/status/quantavil/quantavil-patches/build.yml?branch=main&style=flat-square&label=build)](https://github.com/quantavil/quantavil-patches/actions/workflows/build.yml)
[![Patches](https://img.shields.io/badge/patches-catalog-2563eb?style=flat-square)](patches-list.json)
[![License: GPL v3](https://img.shields.io/badge/license-GPL--3.0-16a34a?style=flat-square)](LICENSE)

</div>

**Patch source**

```text
https://github.com/quantavil/quantavil-patches
```

## Contents

- [Install](#install)
- [What's inside](#whats-inside)
- [Safety](#safety)
- [Documentation](#documentation)
- [Repository layout](#repository-layout)
- [Build from source](#build-from-source)
- [Contributing](#contributing)
- [License](#license)

## Install

1. Install **[Morphe Manager](https://morphe.software)**.
2. Tap **Add to Morphe** above, or add the patch source URL in **Morphe Manager → Sources**.
3. Pick an app, check its tested version and the patch options, then patch.
4. To import by hand, download the newest `.mpp` from **[Releases](https://github.com/quantavil/quantavil-patches/releases)** and use **Settings → Patches → Import patches**.

The remote source updates itself; an imported `.mpp` must be updated by hand. Apps ship as split APKs: patch from an `.xapk`, or let Morphe Manager merge them.

Prefer the command line?

```bash
java -jar morphe-desktop.jar patch -p patches-<version>.mpp \
  -e "Install alongside original" --exclusive \
  --keystore my.keystore -o app.apk app.xapk
```

## What's inside

Generated from `patches-list.json` on every release, so it always matches the bundle. Expand an app for its patches and options.

<!-- PATCHES_START -->
> `main` · 3 patches (no release yet)

### Supported apps

| | App | Package | Tested version | Patches |
| :-: | :--- | :--- | :--- | ---: |
| <img src="assets/chatgpt.png" width="28" alt=""> | [ChatGPT](#app-chatgpt) | `com.openai.chatgpt` | 1.2026.335 | 3 |

<a id="app-chatgpt"></a>
<details>
<summary><strong>ChatGPT</strong> · 3 patches · <code>com.openai.chatgpt</code></summary>

Tested version: **1.2026.335**

| Patch | Default | What it does | Options |
| :--- | :---: | :--- | :--- |
| **Block analytics and tracking** | on | Removes ad-ID, AdServices and install-referrer permissions, disables AdMob start-up and measurement components, and turns Firebase Analytics, Crashlytics, Performance, AppsFlyer, Facebook App Events, and Amazon APS/Nexus metrics into no-ops, and sends Sentry, Datadog, Segment and OpenAI event uploads nowhere. Sign-in, payments, push notifications and the app's own features are not touched. |  |
| **Hide ads** | on | Hides the sponsored cards ChatGPT shows below answers and in search on the Free and Go plans. Answers, chats and images are not changed. |  |
| **Install alongside original** | on | Installs the patched app under its own package name and app name, so the original app stays installed. Push notifications and some sign-in options may not work in the separate copy. Disable it to replace the original app instead. | • Package name suffix<br>• App name<br>• Add "Morphe" to app name |

</details>

<!-- PATCHES_END -->

A re-signed copy fails Play-only checks (Google sign-in, push, Play licence). That is why *Install alongside original* is on by default: keep the store app for those and use the patched copy for the rest.

## Safety

- Patches that only remove clutter or tracking (*Hide ads*, *Block analytics and tracking*) and *Install alongside original* are on by default; patches that change behaviour are off.
- Patches never touch server-side billing, Play Integrity or hardware attestation.
- The bundle holds no secrets and does no background network activity.
- Each app page in [docs/](docs/README.md) says what was tested on a device and what was not.

Patches modify third-party apps. Use them only on APKs you may modify, and respect each app's terms and the laws that apply to you.

## Documentation

| Document | Description |
| :--- | :--- |
| [Documentation index](docs/README.md) | Per-app status, limits and how each was verified |
| [ChatGPT](docs/CHATGPT.md) | Tested version, patch status, sign-in limits, how to get the stock APK |
| [Contributing](CONTRIBUTING.md) | How to add an app, rules and PR checklist |
| [Security policy](SECURITY.md) | Private vulnerability reporting |
| [Code of conduct](CODE_OF_CONDUCT.md) | Community expectations |
| [Changelog](CHANGELOG.md) | Release history (written by the release workflow) |

## Repository layout

```text
patches/src/main/kotlin/app/quantavil/patches/
  shared/               patches that work on every app; Constants.kt lists the apps
  <app>/<feature>/      Fingerprints.kt + <Feature>Patch.kt for one app
extensions/             plain-Java code injected into apps (added with the first patch that needs it)
docs/                   one page per app
.github/scripts/        README catalog generator
```

## Build from source

Requirements: JDK 17 or 21, the Android SDK, and a GitHub token with `read:packages` (the Morphe plugin is served from GitHub Packages).

```bash
git clone https://github.com/quantavil/quantavil-patches.git && cd quantavil-patches
export GITHUB_ACTOR=<your-github-login> GITHUB_TOKEN=<token with read:packages>
./gradlew patches:build        # patches/build/libs/patches-<version>.mpp
```

Releases follow [Conventional Commits](https://www.conventionalcommits.org/) and are cut from `main` by the **Release** workflow.

## Contributing

Bug reports and focused pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first. Report security problems privately through [SECURITY.md](SECURITY.md), not in a public issue.

## Acknowledgements

Built on the Morphe bundle format and [morphe-patches-template](https://github.com/MorpheApp/morphe-patches-template). The README catalog and docs index follow the layout of [Proteus-Patches](https://github.com/ineednotitle/Proteus-Patches); the build and the two shared patches come from [shopping-morphe-patches](https://github.com/quantavil/shopping-morphe-patches).

## License

[GPL-3.0](LICENSE). This repository contains patches only, no app code. It is not affiliated with Morphe or any app vendor, and is provided as-is, without warranty. To request removal of a patch, open a *Takedown Request* issue.
