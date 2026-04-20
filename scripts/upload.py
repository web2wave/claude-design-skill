#!/usr/bin/env python3
"""Upload image/asset files to web2wave's project-files store and print their URLs.

The web2wave quiz editor accepts any `https://` URL for images, backgrounds,
Lotties, etc. Assets hosted in the project's own file store survive theme
changes and never 404 after third-party redirects. This uploader posts files
to `POST /project-files/upload` (multipart/form-data) and prints the canonical
`url` the API returns so you can drop it straight into your screens JSON.

Usage:
    # One file, default subfolder "assets/images"
    W2W_API_KEY=xxx python scripts/upload.py hero.png

    # Many files at once
    python scripts/upload.py hero.png bg.jpg loader.lottie

    # Custom subfolder
    python scripts/upload.py --path quiz/onboarding hero.png

    # JSON output (handy to feed another script)
    python scripts/upload.py --json hero.png bg.jpg

Environment:
    W2W_API_KEY        (required) API key from Project Settings
    W2W_API_BASE_URL   (optional) default https://api.web2wave.com/api

Response shape from the API (per file):
    { "url": "https://...", "filename": "hero.png", "path": "assets/images/..." }

Limits:
    - 100 MB per file (enforced server-side).
    - Unknown or blocked MIME types → HTTP 422.
"""
from __future__ import annotations
import argparse
import json
import mimetypes
import os
import sys
import urllib.error
import urllib.request
import uuid
from pathlib import Path

DEFAULT_BASE_URL = "https://api.web2wave.com/api"
DEFAULT_PATH = "assets/images"
MAX_BYTES = 100 * 1024 * 1024  # 100 MB
# Cloudflare (in front of api.web2wave.com) 403s the default urllib UA.
USER_AGENT = "web2wave-quiz-skill/0.1 (+https://github.com/web2wave/web2wave-docs)"


def die(msg: str, code: int = 1) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(code)


def build_multipart_body(file_path: Path, subpath: str | None) -> tuple[bytes, str]:
    """Build a multipart/form-data body. Returns (body_bytes, content_type)."""
    boundary = f"----w2w{uuid.uuid4().hex}"
    crlf = b"\r\n"
    parts: list[bytes] = []

    mime, _ = mimetypes.guess_type(file_path.name)
    mime = mime or "application/octet-stream"

    # `path` field (optional, comes first so servers that stream get it early)
    if subpath:
        parts.append(f"--{boundary}".encode())
        parts.append(b'Content-Disposition: form-data; name="path"')
        parts.append(b"")
        parts.append(subpath.encode("utf-8"))

    # `file` field
    parts.append(f"--{boundary}".encode())
    parts.append(
        f'Content-Disposition: form-data; name="file"; filename="{file_path.name}"'.encode("utf-8")
    )
    parts.append(f"Content-Type: {mime}".encode())
    parts.append(b"")
    parts.append(file_path.read_bytes())

    # closing boundary
    parts.append(f"--{boundary}--".encode())
    parts.append(b"")

    body = crlf.join(parts)
    return body, f"multipart/form-data; boundary={boundary}"


def upload_one(file_path: Path, subpath: str | None, base_url: str, api_key: str) -> dict:
    size = file_path.stat().st_size
    if size == 0:
        die(f"{file_path} is empty")
    if size > MAX_BYTES:
        die(f"{file_path} is {size} bytes; API limit is 100 MB")

    body, content_type = build_multipart_body(file_path, subpath)
    url = f"{base_url}/project-files/upload"
    req = urllib.request.Request(
        url,
        data=body,
        method="POST",
        headers={
            "api_key": api_key,
            "Accept": "application/json",
            "Content-Type": content_type,
            "Content-Length": str(len(body)),
            "User-Agent": USER_AGENT,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            raw = resp.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="replace")
        die(f"HTTP {e.code} POST {url}: {err_body}")
    except urllib.error.URLError as e:
        die(f"network error POST {url}: {e.reason}")
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        die(f"invalid JSON response from {url}: {raw[:200]}")
    if isinstance(data, dict) and data.get("error"):
        die(f"upload failed: {data.get('error_msg', data)}")
    return data


def main() -> int:
    p = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p.add_argument("files", nargs="+", type=Path, help="One or more files to upload")
    p.add_argument(
        "--path",
        default=DEFAULT_PATH,
        help=f'Subfolder to store files under (default: "{DEFAULT_PATH}"). Pass "" for root.',
    )
    p.add_argument("--json", action="store_true", help="Print full JSON response per file")
    p.add_argument("--base-url", default=os.getenv("W2W_API_BASE_URL", DEFAULT_BASE_URL))
    args = p.parse_args()

    api_key = os.getenv("W2W_API_KEY")
    if not api_key:
        die("set W2W_API_KEY in your environment (copy from Project Settings → API Keys)")

    missing = [f for f in args.files if not f.exists()]
    if missing:
        die("file(s) not found: " + ", ".join(str(m) for m in missing))

    subpath = args.path if args.path != "" else None
    results: list[dict] = []
    for f in args.files:
        print(f"POST {args.base_url}/project-files/upload  file={f.name}  path={subpath!r}",
              file=sys.stderr)
        resp = upload_one(f, subpath, args.base_url, api_key)
        results.append({"source": str(f), **resp})
        print(f"  → {resp.get('url', resp)}", file=sys.stderr)

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for r in results:
            print(r.get("url", ""))

    return 0


if __name__ == "__main__":
    sys.exit(main())
