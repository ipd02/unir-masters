#!/usr/bin/env python3
from pathlib import Path
import re
import sys
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
IGNORED_PARTS = {".git", "__pycache__"}
BINARY_SUFFIXES = {
    ".7z", ".class", ".doc", ".docx", ".e01", ".gif", ".gz", ".img",
    ".jar", ".jpeg", ".jpg", ".mat", ".mem", ".pcap", ".pcapng",
    ".pdf", ".png", ".pyc", ".raw", ".tar", ".xlsx", ".zip",
}
FORBIDDEN = {
    "email address": re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.I),
    "private IPv4 address": re.compile(
        r"\b(?:10(?:\.\d{1,3}){3}|192\.168(?:\.\d{1,3}){2}|172\.(?:1[6-9]|2\d|3[01])(?:\.\d{1,3}){2})\b"
    ),
    "MAC address": re.compile(r"\b(?:[0-9A-F]{2}:){5}[0-9A-F]{2}\b", re.I),
    "credential hash label": re.compile(r"\b(?:MD5|SHA-?1)\s+(?:hash|checksum)\s*:", re.I),
    "secret marker": re.compile(r"BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY|AKIA[0-9A-Z]{16}"),
}
LINK = re.compile(r"\[[^]]+\]\(([^)]+)\)")


def main() -> int:
    errors = []
    files = [
        path for path in ROOT.rglob("*")
        if path.is_file() and not any(part in IGNORED_PARTS for part in path.parts)
    ]

    for path in files:
        relative = path.relative_to(ROOT)
        try:
            str(relative).encode("ascii")
        except UnicodeEncodeError:
            errors.append(f"non-ASCII path: {relative}")

        data = path.read_bytes()
        if path.suffix.lower() in BINARY_SUFFIXES or b"\x00" in data:
            errors.append(f"binary file: {relative}")
            continue

        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            errors.append(f"non-UTF-8 text: {relative}")
            continue
        for label, pattern in FORBIDDEN.items():
            if pattern.search(text):
                errors.append(f"{label}: {relative}")

        if path.suffix == ".md":
            for target in LINK.findall(text):
                if target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                clean_target = unquote(target.split("#", 1)[0])
                resolved = (path.parent / clean_target).resolve()
                try:
                    resolved.relative_to(ROOT)
                except ValueError:
                    errors.append(f"link leaves repository in {relative}: {target}")
                    continue
                if clean_target and not resolved.exists():
                    errors.append(f"broken link in {relative}: {target}")

    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Validation passed: {len(files)} files checked")
    return 0


if __name__ == "__main__":
    sys.exit(main())
