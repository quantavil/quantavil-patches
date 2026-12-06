# ChatGPT

| | |
|---|---|
| Package | `com.openai.chatgpt` |
| Tested version | 1.2026.335 (versionCode 2633521), split APKs (`base`, `arm64_v8a`, `en`, `xxhdpi`) |
| Min SDK | 32 |

## Patches

| Patch | Default | Status |
|---|---|---|
| Install alongside original | on | Patched and launched on a phone as `com.openai.chatgpt.morphe`; opens to the welcome screen, no crash in `logcat -b crash`. |
| Hide ads | on | Hides the sponsored cards (`AdCard`, `AdHeader`, `AdDisclosureBadge`, `HorizontalAdCardSurface`, `AdFollowUpQuestion`, `SearchAdsContent`, `SearchAdsOverlayContent`), found by the names Compose screens tag themselves with. All seven fingerprints match 1.2026.335 and the patched app launches without a crash. No ad was on screen when tested, so the hiding itself is not yet seen working. |
| Block analytics and tracking | on | Patched and launched on a phone. The app ships none of the SDK classes the method stubs target (0 stubbed), so the effect comes from the manifest flags and from redirecting 12 Sentry, Datadog, Segment and OpenAI event addresses to `quantavil.invalid`. Chat and sign-in addresses are not touched. |

## Limits

- **Sign-in:** *Continue with Google* fails with an "invalid auth request" error. ChatGPT asks Google Play Integrity to confirm it is the official app, Google checks the signing key, and a patched copy is always re-signed, so OpenAI's server rejects the login. No patch can change that check. Sign in with email and password instead. If the account was made with Google, add a password first in the store app or on chatgpt.com (Settings, Security and login, Password, Add). Push notifications also do not work in the patched copy.
- **Verification:** only the first-launch screen was checked. Signed-in behaviour is untested.

## Getting the stock APK

Pull the splits from a device that has the app and zip them with a `manifest.json`:

```bash
adb shell pm path com.openai.chatgpt          # list the splits
adb pull <path> splits/                       # each one
# manifest.json: {"xapk_version":2,"package_name":"com.openai.chatgpt","name":"ChatGPT",
#   "version_code":"2633521","version_name":"1.2026.335","split_apks":[{"file":"base.apk","id":"base"}, ...]}
```
