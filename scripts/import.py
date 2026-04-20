#!/usr/bin/env python3
"""Import a web2wave quiz screens JSON into web2wave via the REST API.

Usage:
    # Update screens on an existing quiz and publish a new version
    W2W_API_KEY=xxx python scripts/import.py --quiz-id 131 path/to/screens.json

    # Create a new quiz and populate it
    W2W_API_KEY=xxx python scripts/import.py \\
        --create --name "My Quiz" --slug my-quiz --paywall-id 89 \\
        path/to/screens.json

    # Same but don't publish a new version
    python scripts/import.py --quiz-id 131 --no-publish screens.json

Environment:
    W2W_API_KEY        (required) API key from Project Settings
    W2W_API_BASE_URL   (optional) default https://api.web2wave.com/api

Run `python scripts/validate.py screens.json` first — this script refuses to
import anything that fails validation.
"""
from __future__ import annotations
import argparse
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VALIDATE = ROOT / "scripts" / "validate.py"

DEFAULT_BASE_URL = "https://api.web2wave.com/api"
# Cloudflare (in front of api.web2wave.com) 403s the default urllib UA.
USER_AGENT = "web2wave-quiz-skill/0.1 (+https://github.com/web2wave/web2wave-docs)"


def die(msg: str, code: int = 1) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(code)


def http(method: str, url: str, api_key: str, body: dict | None = None) -> dict:
    data_bytes = None
    headers = {
        "api_key": api_key,
        "Accept": "application/json",
        "User-Agent": USER_AGENT,
    }
    if body is not None:
        data_bytes = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data_bytes, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="replace")
        die(f"HTTP {e.code} {method} {url}: {err_body}")
    except urllib.error.URLError as e:
        die(f"network error {method} {url}: {e.reason}")
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        die(f"invalid JSON response from {url}: {raw[:200]}")
    return {}


def run_validation(screens_path: Path) -> None:
    if not VALIDATE.exists():
        print("warning: validate.py not found, skipping pre-import validation", file=sys.stderr)
        return
    result = subprocess.run(
        [sys.executable, str(VALIDATE), str(screens_path)],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        print(result.stderr, file=sys.stderr, end="")
        die("validation failed — fix issues above before importing")
    print(result.stdout.strip())


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("screens", type=Path, help="Path to screens JSON file")
    p.add_argument("--quiz-id", type=int, help="Existing quiz ID to update")
    p.add_argument("--create", action="store_true", help="Create a new quiz instead of updating")
    p.add_argument("--name", help="Name for new quiz (required with --create)")
    p.add_argument("--slug", help="URL slug for new quiz (required with --create)")
    p.add_argument("--paywall-id", type=int, help="Paywall ID to link (required with --create)")
    p.add_argument("--theme", default=None)
    p.add_argument("--language", default=None)
    p.add_argument("--country", default=None)
    p.add_argument("--no-publish", action="store_true", help="Don't call /quizzes/versions after update")
    p.add_argument("--skip-validation", action="store_true")
    p.add_argument("--base-url", default=os.getenv("W2W_API_BASE_URL", DEFAULT_BASE_URL))
    args = p.parse_args()

    api_key = os.getenv("W2W_API_KEY")
    if not api_key:
        die("set W2W_API_KEY in your environment (copy from Project Settings → API Keys)")

    if not args.screens.exists():
        die(f"{args.screens} not found")

    if not args.skip_validation:
        run_validation(args.screens)

    screens_raw = args.screens.read_text()
    screens_data = json.loads(screens_raw)

    # Resolve quiz_id
    if args.create:
        missing = [f for f in ("name", "slug", "paywall_id")
                   if getattr(args, f.replace("-", "_").replace("paywall_id", "paywall_id")) is None]
        if not args.name or not args.slug or args.paywall_id is None:
            die("--create requires --name, --slug, and --paywall-id")
        create_body = {
            "paywall_id": args.paywall_id,
            "name": args.name,
            "slug": args.slug,
        }
        if args.theme: create_body["theme"] = args.theme
        if args.language: create_body["language"] = args.language
        if args.country: create_body["country"] = args.country

        print(f"POST {args.base_url}/quizzes  name={args.name!r} slug={args.slug!r}")
        resp = http("POST", f"{args.base_url}/quizzes", api_key, create_body)
        if resp.get("error"):
            die(f"create failed: {resp.get('error_msg', resp)}")
        quiz = resp.get("quiz") or {}
        quiz_id = quiz.get("id")
        if not quiz_id:
            die(f"create succeeded but no quiz.id in response: {resp}")
        print(f"  → created quiz id={quiz_id}")
    elif args.quiz_id:
        quiz_id = args.quiz_id
    else:
        die("pass either --quiz-id <id> or --create --name ... --slug ... --paywall-id ...")

    # Push screens
    print(f"PUT  {args.base_url}/quizzes/screens  quiz_id={quiz_id}  screens={len(screens_data)}")
    resp = http("PUT", f"{args.base_url}/quizzes/screens", api_key, {
        "quiz_id": quiz_id,
        "screens": json.dumps(screens_data),  # API expects JSON-encoded string
    })
    if resp.get("error"):
        die(f"update screens failed: {resp.get('error_msg', resp)}")
    print("  → screens updated")

    # Publish
    if not args.no_publish:
        print(f"POST {args.base_url}/quizzes/versions  quiz_id={quiz_id}")
        resp = http("POST", f"{args.base_url}/quizzes/versions", api_key, {"quiz_id": quiz_id})
        if resp.get("error"):
            die(f"publish failed: {resp.get('error_msg', resp)}")
        version = resp.get("version", "?")
        print(f"  → published version {version}")

    print("\nDone.")
    print(f"Open the quiz in the editor to preview:")
    print(f"  https://app.web2wave.com/quizzes/{quiz_id}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
