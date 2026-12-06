<div align="center">

# Quantavil Patches

**A monorepo of [Morphe](https://morphe.software) patches for Android apps. One folder per app, one bundle, one source to add.**

[![Add to Morphe](add-to-morphe.svg)](https://morphe.software/add-source?github=quantavil/quantavil-patches)

[![Release](https://img.shields.io/github/v/release/quantavil/quantavil-patches?style=flat-square)](https://github.com/quantavil/quantavil-patches/releases/latest)
[![License: GPL v3](https://img.shields.io/badge/license-GPLv3-blue?style=flat-square)](LICENSE)

</div>

---

## Supported apps

| App | Package | Version | Notes |
|---|---|---|---|
| **ChatGPT** | `com.openai.chatgpt` | 1.2026.335 | [docs/CHATGPT.md](docs/CHATGPT.md) |

Every app ships as split APKs: patch from an `.xapk`, or let Morphe Manager merge them.

## Patches

| Patch | ChatGPT | What it does |
|---|---|---|
| **Install alongside original** | ✅ | Installs a separate copy (`<package>.morphe`) with an optional `Add "Morphe" to app name` toggle, so the original app stays untouched. |
| **Block analytics and tracking** | ✅ | Removes ad-ID, AdServices and install-referrer permissions, disables AdMob and Firebase components and the SDK flags that report to a vendor. Sign-in, payments and push are not touched. Off by default. |

A re-signed copy fails Play-only checks (Google sign-in, push, Play licence). That is why *Install alongside original* exists: keep the store app for those and use the patched copy for the rest.

## Install

1. Install [Morphe Manager](https://morphe.software).
2. Tap the **Add to Morphe** button above, or add `https://github.com/quantavil/quantavil-patches` as a patch source.
3. Pick an app, pick patches, patch.

Or from the command line:

```bash
java -jar morphe-desktop.jar patch -p patches-<version>.mpp \
  -e "Install alongside original" --exclusive \
  --keystore my.keystore -o app.apk app.xapk
```

## Layout

```
patches/src/main/kotlin/app/quantavil/patches/
  shared/        patches that work on every app (Constants.kt lists the apps)
  <app>/<feature>/   Fingerprints.kt + <Feature>Patch.kt for one app
extensions/      plain-Java code injected into apps (added with the first patch that needs it)
docs/            one page per app
```

See [CONTRIBUTING.md](CONTRIBUTING.md) to add an app.

## Capture logs

For an issue, run `adb logcat -b crash -d` for crashes, or patch with the CLI and attach its output.

## Legal

Patches only: this repository contains no app code. Apps and their names belong to their owners; this project is not affiliated with them. To request removal, open a *Takedown Request* issue.

## License

[GPL-3.0](LICENSE).
