#!/usr/bin/env python3
"""Fill README.md's patch catalog from patches-list.json.

Everything between <!-- PATCHES_START --> and <!-- PATCHES_END --> is replaced, so the
app and patch tables can never drift from what the bundle really contains. The release
workflow runs this; run it by hand to preview:

    python3 .github/scripts/generate_patches_readme.py quantavil/quantavil-patches main

Layout idea (summary table + one collapsible block per app) after Proteus-Patches
(GPL-3.0), https://github.com/ineednotitle/Proteus-Patches.
"""
import json
import re
import sys
from pathlib import Path

if len(sys.argv) < 3 or "/" not in sys.argv[1]:
    sys.exit("usage: generate_patches_readme.py <owner/repo> <branch> [patches-list.json] [README.md]")
repo, branch = sys.argv[1], sys.argv[2]
data = json.loads(Path(sys.argv[3] if len(sys.argv) > 3 else "patches-list.json").read_text(encoding="utf-8"))
readme = Path(sys.argv[4] if len(sys.argv) > 4 else "README.md")
ICONS = Path("assets")


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def cell(text):
    return (text or "").replace("|", "\\|").replace("\n", " ").strip()


apps, universal = {}, {}
for patch in data["patches"]:
    compat = patch.get("compatiblePackages")
    if not compat:
        universal[patch["name"]] = patch
        continue
    for c in compat:
        app = apps.setdefault(c["packageName"], {"name": c.get("name") or c["packageName"], "targets": c.get("targets") or [], "patches": {}})
        app["patches"][patch["name"]] = patch


def versions(targets):
    out = []
    for t in targets:
        if t.get("version"):
            out.append(t["version"] + (" (experimental)" if t.get("isExperimental") else ""))
    return " · ".join(out) or "any"


def icon(pkg, name):
    for ext in ("png", "jpg", "webp"):
        if (ICONS / f"{slug(name)}.{ext}").is_file():
            return f'<img src="assets/{slug(name)}.{ext}" width="28" alt="">'
    return ""


def patch_table(patches):
    rows = ["| Patch | Default | What it does | Options |", "| :--- | :---: | :--- | :--- |"]
    for p in sorted(patches, key=lambda x: x["name"]):
        opts = "<br>".join("• " + cell(o.get("title") or o.get("key")) for o in p.get("options") or [])
        rows.append(f"| **{cell(p['name'])}** | {'on' if p.get('default') else 'off'} | {cell(p.get('description'))} | {opts} |")
    return "\n".join(rows)


tag = f"v{data['version']}" if data.get("version") and data["version"] != "0.0.0" else None
head = f"> **[{tag}](https://github.com/{repo}/releases/tag/{tag})** · `{branch}` · {len(data['patches'])} patches" if tag else f"> `{branch}` · {len(data['patches'])} patches (no release yet)"
lines = [head, "", "### Supported apps", "", "| | App | Package | Tested version | Patches |", "| :-: | :--- | :--- | :--- | ---: |"]
for pkg, app in sorted(apps.items(), key=lambda kv: kv[1]["name"].lower()):
    lines.append(f"| {icon(pkg, app['name'])} | [{app['name']}](#app-{slug(app['name'])}) | `{pkg}` | {versions(app['targets'])} | {len(app['patches'])} |")
if universal:
    lines.append(f"| | [Universal patches](#universal-patches) | any app | any | {len(universal)} |")
lines.append("")
for pkg, app in sorted(apps.items(), key=lambda kv: kv[1]["name"].lower()):
    lines += [f'<a id="app-{slug(app["name"])}"></a>', "<details>",
              f"<summary><strong>{app['name']}</strong> · {len(app['patches'])} patches · <code>{pkg}</code></summary>", "",
              f"Tested version: **{versions(app['targets'])}**", "", patch_table(app["patches"].values()), "", "</details>", ""]
if universal:
    lines += ['<a id="universal-patches"></a>', "<details>", f"<summary><strong>Universal patches</strong> · {len(universal)}</summary>", "",
              patch_table(universal.values()), "", "</details>", ""]

text = readme.read_text(encoding="utf-8")
new, n = re.subn(r"<!-- PATCHES_START -->.*?<!-- PATCHES_END -->", lambda _: "<!-- PATCHES_START -->\n" + "\n".join(lines) + "\n<!-- PATCHES_END -->", text, flags=re.S)
if n != 1:
    sys.exit("README.md must contain exactly one PATCHES_START/PATCHES_END marker pair")
readme.write_text(new, encoding="utf-8")
print(f"README catalog: {len(apps)} apps, {len(data['patches'])} patches")
