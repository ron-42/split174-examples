"""Starts a split from one of these folders and prints its link. Needs only Python.

Usage: python3 run.py 2 [--pdf] [--url http://localhost:8080]
"""

import argparse
import base64
import getpass
import json
import os
import sys
import urllib.error
import urllib.request
from http.cookiejar import CookieJar
from pathlib import Path

EXAMPLES = Path(__file__).parent


def main() -> None:
    options = argparse.ArgumentParser()
    options.add_argument("number", help="1, 2 or 3")
    options.add_argument("--pdf", action="store_true", help="send the PDF. Needs live mode")
    options.add_argument("--url", default="http://localhost:8080")
    chosen = options.parse_args()
    folder = next(iter(EXAMPLES.glob(f"{chosen.number}-*")), None)
    if folder is None:
        sys.exit(f"There is no example {chosen.number}.")

    browser = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(CookieJar()))

    def call(path: str, body: dict | None = None) -> dict:
        data = None if body is None else json.dumps(body).encode()
        headers = {"Content-Type": "application/json"}
        request = urllib.request.Request(f"{chosen.url}/api{path}", data, headers)
        try:
            with browser.open(request, timeout=30) as reply:
                return json.load(reply)
        except urllib.error.HTTPError as error:
            sys.exit(f"Not started: {error.read().decode()}")
        except OSError:
            sys.exit(f"Nothing answers at {chosen.url}. Run: make up")

    if not call("/session")["signed_in"]:
        password = os.environ.get("DEMO_PASSWORD") or getpass.getpass("Demo password: ")
        call("/login", {"password": password})
    case = json.loads((folder / "details.json").read_text())
    case["timelog_csv"] = (folder / "timelog.csv").read_text()
    if chosen.pdf:
        case["invoice_pdf"] = base64.b64encode((folder / "invoice.pdf").read_bytes()).decode()
    else:
        case["invoice_csv"] = (folder / "invoice.csv").read_text()
    case_id = call("/cases", case)["id"]
    call(f"/cases/{case_id}/run", {})
    print(f"Started {folder.name}. Watch it at {chosen.url}/c/{case_id}/run")


if __name__ == "__main__":
    main()
