# AGENTS.md

Guidance for AI agents working in this repo. Humans: see [CONTRIBUTING.md](CONTRIBUTING.md).

## What this is

`quantavil/quantavil-patches`, a monorepo of [Morphe](https://morphe.software) patches, one app per folder. First app: **ChatGPT** (`com.openai.chatgpt`). Licence GPL-3.0.

## Layout

| Path | What |
|---|---|
| `patches/src/main/kotlin/app/quantavil/patches/shared/` | `Constants.kt` (every app), `InstallAlongsidePatch`, `BlockAnalyticsPatch`. |
| `patches/src/main/kotlin/app/quantavil/patches/<app>/<feature>/` | Thin per-app patches: fingerprints and hooks. |
| `extensions/extension/` | Plain-Java extension (not created until a patch needs one). |
| `docs/` | One page per app. |
| `.github/scripts/generate_patches_readme.py` | Fills the README catalog between `PATCHES_START`/`PATCHES_END`; run by the release. Never hand-edit that block. |
| `patches-list.json`, `patches-bundle.json`, `CHANGELOG.md`, `gradle.properties` | Release outputs. Do not hand-edit. |

## Rules

- Logic in a plain-Java extension, patches thin; JVM tests cover the logic.
- Never guess app code or traffic. Fingerprint stable surface and say which.
- Every patch must print `Applied:` on a real stock APK; install, launch, check `logcat -b crash`, and report honestly what was and was not tested.
- Never bypass a device lock screen; ask the user to unlock.
- Commits: Conventional Commits, no `Co-Authored-By` or AI-attribution lines.
- Adding an app: `Constants.kt` entry, patch package, `docs/<APP>.md`, `assets/<app>.png`, docs index and README Documentation rows (the catalog is generated).

## Build, patch, release

```bash
export JAVA_HOME=/usr/lib/jvm/java-17-openjdk
export ANDROID_HOME=~/Android/Sdk GITHUB_ACTOR=$(gh api user -q .login) GITHUB_TOKEN=$(gh auth token)
./gradlew patches:build
```

Patch with `~/.local/opt/morphe/morphe-desktop-2.6.3-all.jar` and `~/test.p12` (see CONTRIBUTING). Release: `gh workflow run release.yml --ref main`, watch until green, then `git pull --rebase origin main`. Pushing and releasing need the user's go-ahead.
