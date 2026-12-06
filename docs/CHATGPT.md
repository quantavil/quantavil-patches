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
| Block analytics and tracking | off | Patched and launched on a phone. The app ships none of the SDK classes the method stubs target (0 stubbed), so only the manifest changes apply. |

## Limits

- **Sign-in:** the patched copy is re-signed, so *Continue with Google* and push notifications may not work. Sign in with email or keep using the store app for that.
- **Verification:** only the first-launch screen was checked. Signed-in behaviour is untested.

## Getting the stock APK

Pull the splits from a device that has the app and zip them with a `manifest.json`:

```bash
adb shell pm path com.openai.chatgpt          # list the splits
adb pull <path> splits/                       # each one
# manifest.json: {"xapk_version":2,"package_name":"com.openai.chatgpt","name":"ChatGPT",
#   "version_code":"2633521","version_name":"1.2026.335","split_apks":[{"file":"base.apk","id":"base"}, ...]}
```
