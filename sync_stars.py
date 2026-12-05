
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
mystars - GitHub Stars Sync
A complete Python replacement for sync-stars.yml

Python: 3.8+
Dependencies: Python standard library + Git
"""

import os
import sys
import json
import urllib.request
import urllib.error
import subprocess

from datetime import datetime, timezone
from pathlib import Path


# ============================================================
# Configuration
# ============================================================

USERNAME = "XiaoZhang-qd"

GITHUB_API = "https://api.github.com"
LANG_COLORS_URL = (
    "https://staticdata.dev/v1/programming-languages.json"
)

OUTPUT_FILE = "stars.json"
TEMP_FILE = "lang-colors.json"

COMMIT_MESSAGE = "chore: auto update stars data"

GIT_USER_NAME = "github-actions[bot]"
GIT_USER_EMAIL = (
    "github-actions[bot]@users.noreply.github.com"
)

# Optional GitHub API token.
# Windows PowerShell:
# $env:GH_TOKEN = "your_token"
#
# macOS / Linux:
# export GH_TOKEN="your_token"

GH_TOKEN = (
    os.environ.get("GH_TOKEN")
    or os.environ.get("GITHUB_TOKEN")
)

ROOT_DIR = Path(__file__).resolve().parent


# ============================================================
# Logger
# ============================================================

def log(message, level="INFO"):
    print(f"[{level}] {message}", flush=True)


# ============================================================
# HTTP
# ============================================================

def http_get(url):
    headers = {
        "User-Agent": "mystars-sync-stars",
        "Accept": "application/vnd.github+json",
    }

    if GH_TOKEN and url.startswith(GITHUB_API):
        headers["Authorization"] = f"Bearer {GH_TOKEN}"

    request = urllib.request.Request(
        url,
        headers=headers,
        method="GET"
    )

    with urllib.request.urlopen(
        request,
        timeout=60
    ) as response:
        return response.read()


def download_json(url):
    return json.loads(http_get(url).decode("utf-8"))


# ============================================================
# Step 1: Download Programming Language Colors
# Original: curl -sL
# ============================================================

def download_language_colors():
    log("Downloading programming language colors...")

    data = http_get(LANG_COLORS_URL)

    temp_path = ROOT_DIR / TEMP_FILE

    with open(temp_path, "wb") as file:
        file.write(data)

    with open(
        temp_path,
        "r",
        encoding="utf-8"
    ) as file:
        colors = json.load(file)

    if not isinstance(colors, list):
        raise ValueError("Invalid programming language colors")

    log(f"Loaded {len(colors)} language definitions")

    return colors


# ============================================================
# Step 2: Fetch All Starred Repositories
# Original: gh api + jq + while
# ============================================================

def fetch_starred_repositories():
    log(f"Fetching starred repositories for {USERNAME}...")

    all_repos = []
    page = 1

    while True:
        url = (
            f"{GITHUB_API}/users/{USERNAME}/starred"
            f"?per_page=100&page={page}"
        )

        log(f"Fetching page {page}...")

        batch = download_json(url)

        if not batch:
            break

        for repo in batch:
            all_repos.append({
                "full_name": repo.get("full_name"),
                "html_url": repo.get("html_url"),
                "description": repo.get("description"),
                "language": repo.get("language"),
            })

        log(f"Page {page}: {len(batch)} repositories")

        page += 1

    log(f"Total repositories: {len(all_repos)}")

    return all_repos


# ============================================================
# Step 3: Match Programming Language Colors
# Original: jq --slurpfile colors
# ============================================================

def match_language_colors(repositories, colors):
    log("Matching repository language colors...")

    color_map = {}

    for item in colors:
        if isinstance(item, dict):
            color_map[item.get("name")] = item.get("color")

    for repo in repositories:
        language = repo["language"]

        color = color_map.get(language)

        if not color:
            color = "#cccccc"

        repo["color"] = color

    log("Language colors matched")

    return repositories


# ============================================================
# Step 4: Generate stars.json
# Original: date -u + jq -n
# ============================================================

def generate_stars_json(repositories):
    log("Generating stars.json...")

    update_time = datetime.now(
        timezone.utc
    ).strftime("%Y-%m-%d %H:%M UTC")

    result = {
        "update_time": update_time,
        "repos": repositories
    }

    output_path = ROOT_DIR / OUTPUT_FILE

    with open(
        output_path,
        "w",
        encoding="utf-8",
        newline="\n"
    ) as file:
        json.dump(
            result,
            file,
            ensure_ascii=False,
            indent=2
        )
        file.write("\n")

    log(f"Generated {OUTPUT_FILE}")
    log(f"Repository count: {len(repositories)}")
    log(f"Update time: {update_time}")


# ============================================================
# Step 5: Remove Temporary File
# Original: rm -f lang-colors.json
# ============================================================

def remove_temp_file():
    temp_path = ROOT_DIR / TEMP_FILE

    if temp_path.exists():
        temp_path.unlink()
        log("Removed temporary language colors file")


# ============================================================
# Git Helper
# ============================================================

def git(*args, check=True):
    return subprocess.run(
        ["git", *args],
        cwd=str(ROOT_DIR),
        check=check
    )


# ============================================================
# Step 6: Configure Git
# Original: git config --local
# ============================================================

def configure_git():
    log("Configuring Git identity...")

    git(
        "config",
        "--local",
        "user.email",
        GIT_USER_EMAIL
    )

    git(
        "config",
        "--local",
        "user.name",
        GIT_USER_NAME
    )


# ============================================================
# Step 7: Stage stars.json
# Original: git add stars.json
# ============================================================

def stage_changes():
    log("Staging stars.json...")

    git("add", OUTPUT_FILE)


# ============================================================
# Step 8: Check Changes
# Original: git diff --cached --quiet
# ============================================================

def has_changes():
    result = git(
        "diff",
        "--cached",
        "--quiet",
        check=False
    )

    if result.returncode == 0:
        return False

    if result.returncode == 1:
        return True

    raise RuntimeError("Failed to check Git changes")


# ============================================================
# Step 9: Commit Changes
# Original: git commit -m
# ============================================================

def commit_changes():
    log("Committing changes...")

    git(
        "commit",
        "-m",
        COMMIT_MESSAGE
    )


# ============================================================
# Step 10: Push to GitHub
# Original: git push
# ============================================================

def push_changes():
    log("Pushing changes to GitHub...")

    git("push")

    log("Successfully pushed to GitHub", "SUCCESS")


# ============================================================
# Main Workflow
# ============================================================

def main():
    print()
    print("=" * 55)
    print("       mystars - GitHub Stars Synchronizer")
    print("=" * 55)
    print()

    try:
        # Verify Git repository
        git("rev-parse", "--show-toplevel")

        # 1. Download language colors
        colors = download_language_colors()

        # 2. Fetch all starred repositories
        repositories = fetch_starred_repositories()

        # 3. Match language colors
        repositories = match_language_colors(
            repositories,
            colors
        )

        # 4. Generate stars.json
        generate_stars_json(repositories)

        # 5. Remove temporary file
        remove_temp_file()

        # 6. Configure Git
        configure_git()

        # 7. Stage changes
        stage_changes()

        # 8. Check for changes
        if not has_changes():
            log("No updates, skipping commit", "SUCCESS")
            return

        # 9. Commit
        commit_changes()

        # 10. Push
        push_changes()

        print()
        log("All tasks completed successfully!", "SUCCESS")

    except KeyboardInterrupt:
        print()
        log("Operation cancelled by user", "WARNING")
        sys.exit(130)

    except Exception as error:
        print()
        log(str(error), "ERROR")
        sys.exit(1)

    finally:
        # Clean up temporary file if an error occurred
        try:
            remove_temp_file()
        except OSError:
            pass

    print()


if __name__ == "__main__":
    main()
