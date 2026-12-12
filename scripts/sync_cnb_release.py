#!/usr/bin/env python3
"""Mirror published Yingyu installers and their platform-specific signed manifests."""

import base64
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import urllib.error
import urllib.request


FORMAL_GITHUB = "YKT4896/Yingyu"
BETA_GITHUB = "YKT4896/Yingyu-Test"
ANDROID_ABIS = ("arm64-v8a", "armeabi-v7a", "x86_64")
# APK 文件名里的架构标签，与 tools/build.py 的 abi_labels 及客户端保持一致。
ABI_LABELS = {"arm64-v8a": "arm64", "armeabi-v7a": "arm", "x86_64": "x64"}
CNB = "yingyu-player/downloads"
API = f"https://api.cnb.cool/{CNB}/-/releases"
DOWNLOAD = f"https://cnb.cool/{CNB}/-/releases/download"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def cnb_request(path, method="GET", data=None, allow_missing=False):
    request = urllib.request.Request(
        API + path,
        data=None if data is None else json.dumps(data).encode(),
        method=method,
        headers={
            "Accept": "application/vnd.cnb.api+json",
            "Authorization": "Bearer " + os.environ["CNB_TOKEN"],
            "Content-Type": "application/json",
        },
    )
    try:
        with urllib.request.build_opener(NoRedirect()).open(request, timeout=30) as response:
            body = response.read()
            return json.loads(body) if body.strip() else None
    except urllib.error.HTTPError as error:
        if allow_missing and error.code == 404:
            return None
        raise RuntimeError(f"CNB {method} returned HTTP {error.code}") from None


def github_release(repository, path):
    return json.loads(subprocess.check_output(["gh", "api", f"repos/{repository}/releases/{path}"]))


def digest(file):
    with file.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def announcement(body, platform):
    """Extract the platform section, keeping its original heading level.

    Release bodies use either `## Android` or `### Android（arm64-v8a）`, so both
    levels are matched instead of assuming a single fixed heading depth.
    """
    headings = list(re.finditer(r"(?m)^(#{2,3})[ \t]+(.+)$", body))
    for index, heading in enumerate(headings):
        title = heading.group(2).strip().lower()
        if not title.startswith(platform):
            continue
        end = headings[index + 1].start() if index + 1 < len(headings) else len(body)
        return body[heading.start():end].strip()[:8000].rstrip()
    return ""


def sign_manifest(platform, channel, version, tag, packages, notes, key, target):
    def integrity(package):
        return {"size": package.stat().st_size, "sha256": digest(package)}

    package_fields = (
        {"packages": {package.name: integrity(package) for package in packages}}
        if platform == "android"
        else integrity(packages[0])
    )
    text = json.dumps({
        "series": "yingyu-v2",
        "tag": tag,
        "platform": platform,
        "channel": channel,
        "version": version,
        **package_fields,
        "notes": notes,
    }, ensure_ascii=False, separators=(",", ":")).encode()
    signature = subprocess.check_output(["openssl", "dgst", "-sha256", "-sign", str(key)], input=text)
    target.write_text(json.dumps({
        "payload": base64.b64encode(text).decode(),
        "signature": base64.b64encode(signature).decode(),
    }, separators=(",", ":")), encoding="utf-8")


def verify_cnb(tag, source, download_dir):
    print(f"[verify] {source.name}", flush=True)
    target = download_dir / source.name
    try:
        subprocess.run([
            "curl", "--fail", "--silent", "--show-error", "--location", "--proto", "=https",
            "--proto-redir", "=https", "--connect-timeout", "15", "--max-time", "600",
            "--output", str(target), f"{DOWNLOAD}/{tag}/{source.name}",
        ], check=True)
    except subprocess.CalledProcessError as error:
        # Callers treat a failed check as "asset needs (re)uploading", so report a
        # RuntimeError instead of leaking CalledProcessError past their handler.
        raise RuntimeError(f"CNB download failed for {source.name} with exit code {error.returncode}") from None
    if target.stat().st_size != source.stat().st_size or digest(target) != digest(source):
        raise RuntimeError(f"CNB asset differs from its source: {source.name}")
    target.unlink()


def upload_cnb(tag, files, directory):
    """Upload one attachment per container run.

    Uploading together kept the plugin's output buffered until it exited, so a slow
    transfer looked like a silent hang and cost every file when the job timed out.
    One run per file streams the plugin's own progress lines as they happen.
    """
    for item in files:
        print(f"[upload] {item.name} ({item.stat().st_size} bytes)", flush=True)
        process = subprocess.Popen([
            "docker", "run", "--rm", "-e", "CNB_TOKEN",
            "-e", "CNB_API_ENDPOINT=https://api.cnb.cool",
            "-e", "CNB_WEB_ENDPOINT=https://cnb.cool", "-e", f"CNB_REPO_SLUG={CNB}",
            "-e", f"PLUGIN_TAG={tag}", "-e", "PLUGIN_TTL=0",
            "-e", "PLUGIN_ATTACHMENTS=" + item.name,
            "-v", f"{directory}:/workspace:ro", "-w", "/workspace",
            "cnbcool/attachments:latest",
        ], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
        for line in process.stdout or []:
            if not line.lstrip().startswith("##["):
                print(f"  {line.rstrip()}", flush=True)
        code = process.wait()
        if code != 0:
            raise RuntimeError(f"CNB attachment upload failed for {item.name} with exit code {code}")
        print(f"[upload] {item.name} uploaded", flush=True)


def release_packages(label, assets):
    split_names = [f"Yingyu-Android-{ABI_LABELS[abi]}-{label}.apk" for abi in ANDROID_ABIS]
    published = {asset["name"]: asset for asset in assets}
    present = [name for name in split_names if name in published]
    # Mirror any subset of ABIs; a single-ABI release is a valid standalone upload.
    filenames = {
        "android": present,
        "windows": [f"Yingyu-Setup-x64-{label}.exe"],
    }
    packages = {}
    for platform, names in filenames.items():
        for name in names:
            if name not in published:
                continue
            asset = published[name]
            if asset["state"] != "uploaded" or not re.fullmatch(r"sha256:[0-9a-f]{64}", asset.get("digest") or ""):
                raise RuntimeError(f"GitHub asset is not uploaded with a SHA-256 digest: {name}")
            packages.setdefault(platform, []).append(asset)
    if not packages:
        raise RuntimeError(f"No Android or Windows installer found for {label}")
    return packages


def main():
    tag = os.environ["RELEASE_TAG"]
    repository = os.environ["GITHUB_REPOSITORY"]
    formal = re.fullmatch(r"v([0-9]\.[0-9]\.[0-9])", tag)
    beta = re.fullmatch(r"yingyu-(beta\.[0-9]\.[0-9]\.[0-9]\.(?:0|[1-9][0-9]*))", tag)
    if formal and repository == FORMAL_GITHUB:
        channel, version, label = "formal", formal[1], tag
    elif beta and repository in (BETA_GITHUB, FORMAL_GITHUB):
        channel, version, label = "beta", beta[1], beta[1]
    else:
        raise ValueError("Tag and repository do not belong to the same Yingyu release channel")
    if not os.environ.get("CNB_TOKEN") or not os.environ.get("UPDATE_SIGNING_KEY"):
        raise RuntimeError("Configure the two release secrets before running this workflow")
    release = github_release(repository, f"tags/{tag}")
    is_formal = channel == "formal"
    if release["draft"] or not release["published_at"] or release["prerelease"] == is_formal:
        raise RuntimeError("GitHub release visibility does not match the update channel")
    installers = release_packages(label, release["assets"])
    # A single-platform or single-ABI release mirrors automatically; no dispatch required.
    with tempfile.TemporaryDirectory(prefix="yingyu-cnb-") as work:
        directory = Path(work)
        packages = directory / "packages"
        packages.mkdir()
        checks = directory / "checks"
        checks.mkdir()
        key = directory / "signing-key.pem"
        key.touch(mode=0o600)
        key.write_text(os.environ.pop("UPDATE_SIGNING_KEY").strip() + "\n", encoding="ascii")
        output = []
        for platform, assets in installers.items():
            platform_packages = []
            for asset in assets:
                name = asset["name"]
                print(f"[fetch] {name} ({asset['size']} bytes)", flush=True)
                subprocess.run(["gh", "release", "download", tag, "-R", repository, "-p", name, "-D", str(packages)], check=True)
                installer = packages / name
                if installer.stat().st_size != asset["size"] or digest(installer) != asset["digest"][7:]:
                    raise RuntimeError(f"GitHub asset failed verification: {name}")
                platform_packages.append(installer)
            target = packages / f"yingyu-{platform}-update-v2.json"
            # Release notes are deliberately excluded from the signed manifest:
            # editing a GitHub release body must never require re-mirroring to CNB.
            # The manifest carries only installer identity (size/sha256) for update verification.
            sign_manifest(platform, channel, version, tag, platform_packages, "", key, target)
            print(f"[sign] {target.name}", flush=True)
            output.extend([*platform_packages, target])
        key.unlink()
        mirror = cnb_request(f"/tags/{tag}", allow_missing=True)
        if mirror is None:
            mirror = cnb_request("", "POST", {
                "tag_name": tag, "target_commitish": "main", "name": f"Yingyu {label}",
                "body": f"Official Yingyu download mirror. [GitHub release](https://github.com/{repository}/releases/tag/{tag})",
                "prerelease": True, "make_latest": "false",
            })
        existing = {asset["name"] for asset in (mirror.get("assets") or [])}
        print(f"[mirror] tag {tag} id {mirror['id']} existing assets: {sorted(existing) or 'none'}", flush=True)
        to_upload = []
        for item in output:
            if item.suffix == ".json" or item.name not in existing:
                to_upload.append(item)
            else:
                try:
                    verify_cnb(tag, item, checks)
                except RuntimeError:
                    to_upload.append(item)
        print(f"[plan] upload: {[item.name for item in to_upload] or 'nothing, already verified'}", flush=True)
        upload_cnb(tag, to_upload, packages)
        for item in to_upload:
            verify_cnb(tag, item, checks)
        promote = False
        if is_formal:
            # An older single-platform release remains available by tag without
            # replacing the current global latest pointer.
            promote = github_release(repository, "latest")["id"] == release["id"]
        cnb_request("/" + mirror["id"], "PATCH", {
            "prerelease": not is_formal, "make_latest": "true" if promote else "false",
        })
    print(f"Verified and mirrored {tag} ({channel}) to the CNB mirror")


if __name__ == "__main__":
    main()
