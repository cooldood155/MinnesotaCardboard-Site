#!/usr/bin/env python3
"""(AI generated and reviewed (I'm sorry, mncb requires a lot of work))

Posts new test builds (and working builds) to the Discord's tester channels.

Runs when _data/test_build.json or _data/working_build.json changes on main.
A build is only posted if its version or build date changed (not for a fixed
typo). Standard library only.

    BEFORE=<sha> AFTER=<sha> python3 .github/scripts/testers.py
    BUILD=test DRY_RUN=1 python3 .github/scripts/testers.py     (post the current one)
"""

import json
import os
import subprocess
import sys
import urllib.error
import urllib.request

SITE_URL = "https://mncardboard.com"
CHECKLIST_URL = "https://github.com/mncardboard/MNCardboard/issues/85"
REPORT_URL = "https://github.com/mncardboard/MNCardboard/issues/new/choose"
USER_AGENT = "mncardboard-testers/1.0 (+https://mncardboard.com)"
ACCENT = 0xC8102E
MAX_CHANGES = 8

DRY_RUN = os.environ.get("DRY_RUN", "").lower() in ("1", "true", "yes")

BUILDS = {
    "test": {
        "path": "_data/test_build.json",
        "webhook": "DISCORD_TESTERS_WEBHOOK",
        "role": "DISCORD_TESTERS_ROLE",
    },
    "working": {
        "path": "_data/working_build.json",
        "webhook": "DISCORD_WORKING_WEBHOOK",
        "role": "DISCORD_WORKING_ROLE",
    },
}


def load(ref, path):
    if ref is None:
        try:
            return json.load(open(path, encoding="utf-8"))
        except (OSError, ValueError):
            return None
    try:
        return json.loads(subprocess.run(["git", "show", f"{ref}:{path}"], check=True, capture_output=True, text=True).stdout)
    except (subprocess.CalledProcessError, ValueError):
        return None


def is_new(old, new):
    if not new or not new.get("downloads"):
        return False
    if not old:
        return True
    keys = ("version", "built", "built_at", "commit")
    return any(old.get(key) != new.get(key) for key in keys)


def changes_text(build):
    lines = []
    for line in (build.get("changes") or "").splitlines():
        line = line.strip()
        if line.startswith("#### "):
            lines.append(f"**{line[5:]}**")
        elif line.startswith("- "):
            lines.append("• " + line[2:])
        elif line and lines and lines[-1].startswith("• "):
            lines[-1] += " " + line
    bullets = [line for line in lines if line.startswith("• ")]
    if len(bullets) > MAX_CHANGES:
        kept, count = [], 0
        for line in lines:
            if line.startswith("• "):
                count += 1
                if count > MAX_CHANGES:
                    continue
            kept.append(line)
        kept = [line for i, line in enumerate(kept) if line.startswith("• ") or (i + 1 < len(kept) and kept[i + 1].startswith("• "))]
        kept.append(f"…and {len(bullets) - MAX_CHANGES} more on the working build page.")
        lines = kept
    return "\n".join(lines)


def embed_for(kind, build):
    downloads = " · ".join(f"[{d['system']}]({d['url']}) ({d['size']})" for d in build["downloads"])
    if kind == "test":
        title = f"New test build: {build['version']}"
        url = f"{SITE_URL}/try/"
        description = (
            f"Built {build['built']}, works until **{build['works_until']}**.\n\n"
            f"**Download:** {downloads}\n\n"
            f"**Please try:** the [test checklist]({CHECKLIST_URL}), on your own cards.\n"
            f"**Something wrong?** [Report it here]({REPORT_URL}) or post in this channel."
        )
    else:
        title = f"New working build ({build.get('commit', build['built'])})"
        url = f"{SITE_URL}/working-build/"
        changes = changes_text(build)
        description = (
            f"Everything since {build['version']}, built {build['built']}. Not a release: expect bugs.\n\n"
            + (f"{changes}\n\n" if changes else "")
            + f"**Download:** {downloads}"
        )
    return {
        "title": title,
        "url": url,
        "description": description[:4000],
        "color": ACCENT,
        "footer": {"text": "Test builds keep their own collection and never touch your real one."},
    }


def post(kind, build):
    names = BUILDS[kind]
    webhook = os.environ.get(names["webhook"])
    if not webhook:
        print(f"{kind}: no {names['webhook']}, not posted")
        return True
    role = os.environ.get(names["role"], "").strip()
    message = {
        "username": "mncb Test Builds",
        "embeds": [embed_for(kind, build)],
        "allowed_mentions": {"roles": [role] if role else []},
    }
    if role:
        message["content"] = f"<@&{role}>"
    if DRY_RUN:
        print(f"{kind}: would post\n{json.dumps(message, indent=2, ensure_ascii=False)}")
        return True
    req = urllib.request.Request(
        webhook + ("&" if "?" in webhook else "?") + "wait=true",
        data=json.dumps(message).encode(),
        headers={"Content-Type": "application/json", "User-Agent": USER_AGENT},
    )
    try:
        urllib.request.urlopen(req, timeout=30).read()
    except urllib.error.HTTPError as error:
        print(f"{kind}: failed ({error.code} {error.read()[:300]!r})")
        return False
    except (urllib.error.URLError, TimeoutError) as error:
        print(f"{kind}: failed ({error})")
        return False
    print(f"{kind}: posted {build['version']} ({build['built']})")
    return True


def main():
    forced = os.environ.get("BUILD", "").strip()
    ok = True
    if forced:
        for kind in ("test", "working") if forced == "both" else (forced,):
            build = load(None, BUILDS[kind]["path"])
            ok = post(kind, build) and ok if build else ok
        return 0 if ok else 1
    before = os.environ.get("BEFORE", "")
    after = os.environ.get("AFTER", "HEAD")
    if not before or set(before) == {"0"}:
        print("No earlier commit to compare with.")
        return 0
    for kind, names in BUILDS.items():
        old, new = load(before, names["path"]), load(after, names["path"])
        if is_new(old, new):
            ok = post(kind, new) and ok
        else:
            print(f"{kind}: no new build")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
