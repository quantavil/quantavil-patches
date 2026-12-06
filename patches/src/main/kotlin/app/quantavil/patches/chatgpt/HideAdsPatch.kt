package app.quantavil.patches.chatgpt

import app.morphe.patcher.Fingerprint
import app.morphe.patcher.extensions.InstructionExtensions.addInstruction
import app.morphe.patcher.patch.bytecodePatch
import app.quantavil.patches.shared.Constants.CHATGPT_COMPATIBILITY
import com.android.tools.smali.dexlib2.AccessFlags

/*
 * ChatGPT's screens are Jetpack Compose, and every composable tags its root with its own name
 * for Sentry (`sentryTag("AdCard")`). Those names are string constants that survive R8, so they
 * pin a composable without relying on obfuscated class names. A composable that returns before it
 * opens its restart group draws nothing and takes no space.
 *
 * The approach of finding composables by their tag follows lokesh-sparrow/loki-patches (GPL-3.0).
 */

/** A composable that tags itself [tag] and takes exactly [parameterCount] parameters. */
private fun composable(tag: String, parameterCount: Int, static: Boolean = true) = Fingerprint(
    returnType = "V",
    strings = listOf(tag),
    custom = { method, _ ->
        AccessFlags.STATIC.isSet(method.accessFlags) == static &&
            method.parameterTypes.size == parameterCount
    },
)

private val adComposables = listOf(
    composable("AdCard", 13), // one sponsored card, any format
    composable("AdHeader", 12), // advertiser icon and name
    composable("AdDisclosureBadge", 7), // the "Sponsored" label
    composable("HorizontalAdCardSurface", 7), // frame of side-scrolling ad carousels
    composable("AdFollowUpQuestion", 6), // "Ask about this product" under an ad
    composable("SearchAdsContent", 16), // sponsored results in search
    composable("SearchAdsOverlayContent", 5, static = false), // the overlay that hosts them
)

@Suppress("unused")
val hideAdsPatch = bytecodePatch(
    name = "Hide ads",
    description = "Hides the sponsored cards ChatGPT shows below answers and in search on the " +
        "Free and Go plans. Answers, chats and images are not changed.",
    default = true,
) {
    compatibleWith(CHATGPT_COMPATIBILITY)

    execute {
        adComposables.forEach { fingerprint ->
            // A missing composable fails the patch instead of half-applying it.
            fingerprint.method.addInstruction(0, "return-void")
        }
    }
}
