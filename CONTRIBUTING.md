# Contributing

Thanks for helping. This repo holds Morphe patches for many apps; keep each app in its own folder.

## Add an app

1. **Constants:** add a `Compatibility` (name, package, `ApkFileType`, tested `AppTarget` with `versionCode`) to `patches/.../shared/Constants.kt` and to `ALL_COMPATIBILITY`.
2. **Patch:** app-specific work goes in `patches/src/main/kotlin/app/quantavil/patches/<app>/<feature>/` as `Fingerprints.kt` and `<Feature>Patch.kt`. Something that works on every app goes in `shared/`.
3. **Extension:** logic goes in plain Java under `extensions/extension/` (create the module with the first patch that needs it, see the template this repo came from), so JVM tests cover it. Keep patches thin.
4. **Docs:** add `docs/<APP>.md`, a row in `docs/README.md` and the Documentation table, and the app icon as `assets/<app-name-lowercase>.png`. The README's *What's inside* catalog is generated from `patches-list.json` at release (`.github/scripts/generate_patches_readme.py`), so don't edit it by hand.

## Rules

- **Never guess an app's code.** Fingerprint stable surface (framework, AndroidX or Google class names, or the app's own un-renamed packages) and say which in a comment. Every app-specific hook is optional (`methodOrNull`); a hook whose method is found but whose body no longer matches must throw, never skip silently.
- **Every patch must print `Applied:`** when you patch a real stock APK. Install the result, launch it, and check `adb logcat -b crash`. Say in the PR what you did and did not test.
- **Never bypass a device lock screen.**
- **Don't commit APKs, keystores or captured traffic with personal data.**
- Do not hand-edit `CHANGELOG.md`, `gradle.properties`, `patches-bundle.json` or `patches-list.json`; the release workflow writes them.

## Build and patch

```bash
export JAVA_HOME=/usr/lib/jvm/java-17-openjdk
export ANDROID_HOME=~/Android/Sdk GITHUB_ACTOR=$(gh api user -q .login) GITHUB_TOKEN=$(gh auth token)
./gradlew patches:build
java -jar morphe-desktop.jar patch -p patches/build/libs/patches-*[0-9].mpp \
  -e "Install alongside original" --exclusive --keystore ~/test.p12 \
  --keystore-password changeit --keystore-entry-alias test --keystore-entry-password changeit \
  -t ./tmp -o app.apk app.xapk
adb install -r app.apk
```

## Commits and releases

[Conventional Commits](https://www.conventionalcommits.org): `feat:` (minor), `fix:`, `perf:`, `bump:` (patch; use when a patch moves to a newer app version), `docs:`, `chore:`. Releases are cut from `main` by running the **Release** workflow.
