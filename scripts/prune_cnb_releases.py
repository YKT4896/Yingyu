#!/usr/bin/env python3
"""Keep ten CNB versions per platform and channel. Preview unless --apply."""

import argparse
from collections import Counter
from datetime import datetime
import json
import os
import re
import sys
import urllib.request

REPO = "yingyu-player/downloads"
API = f"https://api.cnb.cool/{REPO}/-/releases"
PAGE_SIZE = 50
KEEP = 10
# A release with several architectures still counts once for that platform.
PACKAGES = {
    "android": (r"android", r"apk"),
    "windows": (r"setup|windows", r"exe|msix|msi"),
    "macos": (r"macos|mac", r"dmg|pkg|zip"),
    "ios": (r"ios", r"ipa"),
}


def request(path="", method="GET"):
    token = os.environ.get("CNB_TOKEN")
    if not token:
        raise SystemExit("CNB_TOKEN is not set")
    req = urllib.request.Request(
        API + path,
        method=method,
        headers={
            "Accept": "application/vnd.cnb.api+json",
            "Authorization": "Bearer " + token,
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=60) as response:
        body = response.read()
    return json.loads(body) if body.strip() else None


def identifier(value):
    if not re.fullmatch(r"[A-Za-z0-9_-]+", str(value or "")):
        raise ValueError("Invalid CNB identifier")
    return str(value)


def list_releases():
    seen = {}
    page = 1
    while True:
        batch = request(f"?page={page}&page_size={PAGE_SIZE}")
        if not isinstance(batch, list):
            raise ValueError("Missing CNB release list")
        previous = len(seen)
        for item in batch:
            seen[identifier(item["id"])] = item
        if len(batch) < PAGE_SIZE or len(seen) == previous:
            break
        page += 1
    return list(seen.values())


def channel(tag):
    if re.fullmatch(r"v\d+\.\d+\.\d+", tag):
        return "formal"
    if re.fullmatch(r"yingyu-beta\.\d+\.\d+\.\d+\.\d+", tag):
        return "beta"
    return None


def stamp(release):
    value = release.get("published_at") or release["created_at"]
    date = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if date.tzinfo is None:
        raise ValueError("Missing publication timezone")
    return date


def classify(name, tag):
    label = re.escape(tag.removeprefix("yingyu-"))
    for platform, (prefix, extension) in PACKAGES.items():
        if re.fullmatch(rf"yingyu-{platform}-update-v\d+\.json", name, re.I):
            return platform, "manifest"
        if re.fullmatch(
            rf"yingyu-(?:{prefix})(?:-[a-z0-9_]+)*-{label}\.(?:{extension})", name, re.I
        ):
            return platform, "package"
    return None, None


def inventory(release):
    assets = release["assets"]
    if not isinstance(assets, list):
        raise ValueError("Incomplete CNB asset list")
    result = {identifier(a["id"]): a["name"] for a in assets}
    if len(result) != len(assets) or len(set(result.values())) != len(assets):
        raise ValueError("Ambiguous asset IDs or names")
    return result


def plan(releases):
    counts = Counter()
    actions = []
    eligible = [r for r in releases if channel(r["tag_name"]) and not r.get("draft")]
    for release in sorted(eligible, key=lambda r: (stamp(r), r["tag_name"]), reverse=True):
        tag = release["tag_name"]
        group = channel(tag)
        if not release.get("assets"):
            detail = request("/" + identifier(release["id"]))
            if detail["tag_name"] != tag or detail.get("draft"):
                raise RuntimeError("CNB release changed during inventory")
            if not detail.get("assets"):
                print("skip empty release", tag)
                continue
            release = detail
        assets = inventory(release)
        kinds = {key: classify(name, tag) for key, name in assets.items()}
        platforms = {p for p, kind in kinds.values() if kind == "package"}
        expired = set()
        for platform in sorted(platforms):
            counts[group, platform] += 1
            if counts[group, platform] > KEEP:
                expired.add(platform)
        if not expired or release.get("is_latest"):
            continue
        # Leave other platforms and any unknown attachments untouched.
        remove = [key for key, (p, _) in kinds.items() if p in expired]
        remove.sort(key=lambda key: kinds[key][1] != "manifest")
        actions.append((release, remove))
    print("version counts:", dict(counts))
    return reversed(actions)


def apply_action(release, remove):
    path = "/" + identifier(release["id"])
    current = request(path)
    before = inventory(release)
    if (current["tag_name"] != release["tag_name"] or current.get("draft")
            or current.get("is_latest") or stamp(current) != stamp(release)
            or inventory(current) != before):
        raise RuntimeError("CNB release changed, skipping deletion")
    if set(remove) == set(before):
        request(path, method="DELETE")
        return
    for key in remove:
        request(f"{path}/assets/{key}", method="DELETE")
        del before[key]
    if inventory(request(path)) != before:
        raise RuntimeError("Unexpected CNB attachments after pruning")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    releases = list_releases()
    print(f"repo={REPO} releases={len(releases)} keep={KEEP} apply={args.apply}")
    failures = 0
    for release, remove in plan(releases):
        assets = inventory(release)
        scope = "release" if len(remove) == len(assets) else "assets"
        print(scope, release["tag_name"], [assets[key] for key in remove])
        if args.apply:
            try:
                apply_action(release, remove)
            except (OSError, RuntimeError, ValueError, KeyError) as error:
                failures += 1
                print("failed", release["tag_name"], error, file=sys.stderr)
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
