package app.quantavil.patches.shared

import app.morphe.patcher.patch.ApkFileType
import app.morphe.patcher.patch.AppTarget
import app.morphe.patcher.patch.Compatibility

/**
 * One [Compatibility] per supported app. Add a new app here first, then give it its own
 * package under `patches/<app>/`. Update the target version when the supported app changes.
 */
object Constants {

    val CHATGPT_COMPATIBILITY = Compatibility(
        name = "ChatGPT",
        packageName = "com.openai.chatgpt",
        appIconColor = 0x10A37F,
        apkFileType = ApkFileType.XAPK,
        targets = listOf(
            AppTarget(version = "1.2026.335", versionCode = 2633521),
        ),
    )

    /** Every supported app, used by patches that apply to all of them. */
    val ALL_COMPATIBILITY = arrayOf(
        CHATGPT_COMPATIBILITY,
    )
}
