"""Export the pinned Linux GNU amd64 uv archive checksum to GitHub Actions."""

import os
import re
import tomllib
from pathlib import Path

PIN = re.compile(
    r"^# renovate: datasource=github-release-attachments depName=astral-sh/uv\n"
    r'^required-version\s*=\s*"==(?P<version>[0-9]+\.[0-9]+\.[0-9]+)"\n'
    r"^# uv-sha256: (?P<sha256>[a-f0-9]{64})$",
    re.MULTILINE,
)


def main() -> None:
    """Fail before setup-uv if the project checksum is missing or malformed."""
    text = Path("pyproject.toml").read_text(encoding="utf-8")
    match = PIN.search(text)
    uv = tomllib.loads(text)["tool"]["uv"]
    if (
        match is None
        or text.count("uv-sha256:") != 1
        or uv["required-version"] != f"=={match['version']}"
    ):
        raise SystemExit("Expected one valid uv SHA-256 pin next to required-version")
    with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as output:
        output.write(f"sha256={match['sha256']}\n")


if __name__ == "__main__":
    main()
