#!/usr/bin/env python3
"""Keep the CNB mirror inside the agreed release retention policy.

Policy agreed on 2026-12-11:
  formal channel: keep the newest 5 releases
  beta channel:   keep the newest 10 releases, and nothing older than 180 days

Only releases are removed; git tags stay untouched (delete_git_tag=false).
The newest release and any `latest` / `stable` tag are never removed.
Dry-run by default: pass --apply to actually delete.

Deletion uses the release id endpoint `DELETE /-/releases/{id}`; the tag based
path returns a gateway 404, so it must not be used.
"""

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone

REPO = os.environ.get("CNB_REPO", "yingyu-player/downloads")
API = f"https://api.cnb.cool/{REPO}/-/releases"
PAGE_SIZE = 100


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


def list_releases():
    """Collect every release. The mirror ignores paging, so dedupe by id."""
    seen, ordered, page = set(), [], 1
    while True:
        batch = request(f"?page={page}&page_size={PAGE_SIZE}")
        if not isinstance(batch, list) or not batch:
            break
        fresh = [item for item in batch if item.get("id") not in seen]
        if not fresh:
            break
        for item in fresh:
            seen.add(item.get("id"))
            ordered.append(item)
        if len(batch) < PAGE_SIZE:
            break
        page += 1
    return ordered


def stamp(release):
    for field in ("published_at", "created_at"):
        value = release.get(field)
        if value:
            return datetime.fromisoformat(value.replace("Z", "+00:00"))
    return datetime.min.replace(tzinfo=timezone.utc)


def is_beta(tag):
    return "beta" in tag.lower()


def plan(releases, formal_keep, beta_keep, beta_days):
    now = datetime.now(timezone.utc)
    cutoff = now - timedelta(days=beta_days)
    pinned = {
        release["id"]
        for release in releases
        if release.get("is_latest") or release["tag_name"].lower() in {"latest", "stable"}
    }

    def split(items, keep, cutoff=None):
        """Newest `keep` survive; expired items and the pinned ones are kept too."""
        ordered = sorted(items, key=stamp, reverse=True)
        expired, recent = [], []
        for item in ordered:
            (expired if cutoff and stamp(item) < cutoff else recent).append(item)
        drop = expired + recent[keep:]
        return [item for item in drop if item["id"] not in pinned]

    formal = [release for release in releases if not is_beta(release["tag_name"])]
    beta = [release for release in releases if is_beta(release["tag_name"])]

    return [release for release in releases if release["id"] in pinned], \
        split(formal, formal_keep), split(beta, beta_keep, cutoff)


def describe(release):
    return {
        "tag": release["tag_name"],
        "id": release["id"],
        "channel": "beta" if is_beta(release["tag_name"]) else "formal",
        "published_at": release.get("published_at") or release.get("created_at"),
        "size": sum(asset.get("size") or 0 for asset in release.get("assets") or []),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--formal-keep", type=int, default=5)
    parser.add_argument("--beta-keep", type=int, default=10)
    parser.add_argument("--beta-days", type=int, default=180)
    parser.add_argument("--apply", action="store_true", help="delete instead of listing")
    args = parser.parse_args()

    releases = list_releases()
    pinned, formal_drop, beta_drop = plan(releases, args.formal_keep, args.beta_keep, args.beta_days)
    drop = formal_drop + beta_drop

    print(f"repo={REPO} releases={len(releases)} formal_keep={args.formal_keep} "
          f"beta_keep={args.beta_keep} beta_days={args.beta_days} apply={args.apply}")
    print("pinned:", json.dumps([release["tag_name"] for release in pinned], ensure_ascii=False))
    print(f"planned deletions: {len(drop)}")
    for release in drop:
        print("  drop", json.dumps(describe(release), ensure_ascii=False))

    if not drop:
        print("nothing to do")
        return 0
    if not args.apply:
        print("dry-run: nothing deleted")
        return 0

    failures = 0
    for release in drop:
        try:
            request("/" + str(release["id"]), method="DELETE")
            print("  deleted", release["tag_name"])
        except urllib.error.HTTPError as error:
            failures += 1
            print(f"  failed {release['tag_name']} HTTP {error.code}", file=sys.stderr)
    print(f"deleted={len(drop) - failures} failed={failures}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
