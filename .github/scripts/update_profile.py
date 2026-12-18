"""Synchronize live GitHub repository metrics, telemetry SVGs, and README table."""

from __future__ import annotations

import html
import json
import os
import re
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

USERNAME = os.getenv("GITHUB_USERNAME", "Aruvi-code")
TOKEN = os.getenv("GITHUB_TOKEN", "")
ROOT = Path(__file__).resolve().parents[2]
README_PATH = ROOT / "README.md"
ASSETS_DIR = ROOT / "assets"

LANG_COLORS = {
    "Python": "#3572A5",
    "JavaScript": "#F1E05A",
    "HTML": "#E34C26",
    "CSS": "#563D7C",
    "Dockerfile": "#384D54",
    "TypeScript": "#3178C6",
    "Shell": "#89E051",
    "SQL": "#E38C00",
}
FALLBACK_COLORS = ["#38BDF8", "#818CF8", "#34D399", "#F59E0B", "#F472B6"]

THEMES = {
    "dark": {
        "bg": "#0B1120",
        "panel": "#111827",
        "border": "#1E293B",
        "title": "#F8FAFC",
        "text": "#CBD5E1",
        "muted": "#94A3B8",
        "accent": "#38BDF8",
        "track": "#1E293B",
    },
    "light": {
        "bg": "#FFFFFF",
        "panel": "#F8FAFC",
        "border": "#CBD5E1",
        "title": "#0F172A",
        "text": "#334155",
        "muted": "#64748B",
        "accent": "#0284C7",
        "track": "#E2E8F0",
    },
}


def github_get(url: str) -> dict | list:
    """Perform an authenticated GitHub REST API GET request."""
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USERNAME}-profile-automation",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def compute_languages(repos: list[dict]) -> list[tuple[str, int, float, str]]:
    """Aggregate byte counts across non-fork repositories."""
    totals: dict[str, int] = {}
    for repo in repos:
        if repo.get("fork") or repo.get("name") == USERNAME:
            continue
        langs_url = repo.get("languages_url")
        if not langs_url:
            continue
        try:
            lang_map = github_get(langs_url)
        except urllib.error.URLError:
            continue
        for lang, byte_count in lang_map.items():
            totals[lang] = totals.get(lang, 0) + int(byte_count)

    grand_total = sum(totals.values()) or 1
    ranked = sorted(totals.items(), key=lambda item: item[1], reverse=True)[:5]
    result: list[tuple[str, int, float, str]] = []
    for idx, (lang, count) in enumerate(ranked):
        pct = round((count / grand_total) * 100, 1)
        color = LANG_COLORS.get(lang, FALLBACK_COLORS[idx % len(FALLBACK_COLORS)])
        result.append((lang, count, pct, color))
    return result


def render_telemetry_svg(
    theme_name: str,
    user: dict,
    repos: list[dict],
    languages: list[tuple[str, int, float, str]],
    synced_at: str,
) -> str:
    """Render a dark or light telemetry SVG card from live GitHub data."""
    t = THEMES[theme_name]
    project_repos = [r for r in repos if not r.get("fork")]
    total_stars = sum(int(r.get("stargazers_count", 0)) for r in project_repos)
    total_forks = sum(int(r.get("forks_count", 0)) for r in project_repos)
    public_repos = int(user.get("public_repos", len(project_repos)))
    followers = int(user.get("followers", 0))

    bar_width = 500.0
    total_pct = sum(item[2] for item in languages) or 100.0
    cursor_x = 0.0
    bar_segments = []
    for lang, _, pct, color in languages:
        seg_w = max((pct / total_pct) * bar_width, 4.0)
        bar_segments.append(
            f'<rect x="{cursor_x:.1f}" y="0" width="{seg_w:.1f}" height="12" fill="{color}"/>'
        )
        cursor_x += seg_w

    legend_items = []
    for idx, (lang, _, pct, color) in enumerate(languages):
        col = idx % 2
        row = idx // 2
        lx = col * 255
        ly = row * 28
        safe_lang = html.escape(lang)
        legend_items.append(
            f'<g transform="translate({lx}, {ly})">'
            f'<circle cx="6" cy="6" r="5" fill="{color}"/>'
            f'<text x="18" y="10" fill="{t["text"]}" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, sans-serif" font-size="13" font-weight="600">{safe_lang}</text>'
            f'<text x="230" y="10" text-anchor="end" fill="{t["muted"]}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="12.5">{pct:.1f}%</text>'
            f"</g>"
        )

    metrics = [
        ("Public Repos", str(public_repos), "#38BDF8"),
        ("Total Stars", str(total_stars), "#F59E0B"),
        ("Total Forks", str(total_forks), "#818CF8"),
        ("Followers", str(followers), "#2DD4BF"),
    ]
    metric_cards = []
    for idx, (label, val, dot_color) in enumerate(metrics):
        mx = idx * 130
        metric_cards.append(
            f'<g transform="translate({mx}, 0)">'
            f'<rect x="0" y="0" width="118" height="78" rx="10" fill="{t["panel"]}" stroke="{t["border"]}" stroke-width="1"/>'
            f'<rect x="0" y="0" width="118" height="3" rx="1.5" fill="{dot_color}"/>'
            f'<text x="14" y="38" fill="{t["title"]}" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, sans-serif" font-size="25" font-weight="800">{html.escape(val)}</text>'
            f'<text x="14" y="60" fill="{t["muted"]}" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, sans-serif" font-size="11.5" font-weight="600">{html.escape(label)}</text>'
            f"</g>"
        )

    return f"""<svg width="100%" viewBox="0 0 1200 220" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="GitHub Telemetry">
  <defs>
    <clipPath id="barClip_{theme_name}">
      <rect x="0" y="0" width="500" height="12" rx="6"/>
    </clipPath>
  </defs>
  <rect x="2" y="2" width="1196" height="216" rx="16" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1.2"/>

  <!-- Left Panel: Engineering Metrics -->
  <text x="36" y="40" fill="{t["accent"]}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="12" font-weight="700" letter-spacing="1">GITHUB TELEMETRY · @{html.escape(USERNAME.upper())}</text>
  <text x="36" y="64" fill="{t["title"]}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="19" font-weight="700">Repository &amp; Profile Metrics</text>
  <g transform="translate(36, 86)">
    {"".join(metric_cards)}
  </g>
  <text x="36" y="192" fill="{t["muted"]}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11">Last synced: {html.escape(synced_at)}</text>

  <!-- Divider -->
  <line x1="596" y1="28" x2="596" y2="192" stroke="{t["border"]}" stroke-width="1"/>

  <!-- Right Panel: Language Breakdown -->
  <text x="636" y="40" fill="{t["accent"]}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="12" font-weight="700" letter-spacing="1">CODEBASE COMPOSITION</text>
  <text x="636" y="64" fill="{t["title"]}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="19" font-weight="700">Most Used Languages (Live Byte Share)</text>

  <g transform="translate(636, 88)">
    <rect x="0" y="0" width="500" height="12" rx="6" fill="{t["track"]}"/>
    <g clip-path="url(#barClip_{theme_name})">
      {"".join(bar_segments)}
    </g>
  </g>

  <g transform="translate(636, 120)">
    {"".join(legend_items)}
  </g>
</svg>
"""


def build_repo_table(repos: list[dict], synced_at: str) -> str:
    """Build a Markdown table of active non-profile repositories."""
    rows = [
        "| Repository | Domain & Summary | Primary Stack | Stars | Updated |",
        "| :--- | :--- | :---: | :---: | :---: |",
    ]
    filtered = [
        r for r in repos if not r.get("fork") and r.get("name") != USERNAME
    ]
    for repo in filtered[:6]:
        name = repo["name"]
        url = repo["html_url"]
        desc = (repo.get("description") or "Active engineering repository").strip()
        desc = desc.replace("|", "\\|")
        lang = repo.get("language") or "Multi"
        stars = repo.get("stargazers_count", 0)
        updated = repo.get("updated_at", "")[:10]
        rows.append(
            f"| [**{name}**]({url}) | {desc} | `{lang}` | {stars} | `{updated}` |"
        )
    rows.append("")
    rows.append(f"<sub>Auto-synced with GitHub API on `{synced_at}`</sub>")
    return "\n".join(rows)


def update_readme(table_md: str) -> bool:
    """Replace the REPO-LIST marker block in README.md."""
    if not README_PATH.exists():
        return False
    original = README_PATH.read_text(encoding="utf-8")
    pattern = re.compile(
        r"(<!-- REPO-LIST:START -->).*?(<!-- REPO-LIST:END -->)",
        re.DOTALL,
    )
    replacement = f"\\1\n{table_md}\n\\2"
    updated, count = pattern.subn(replacement, original, count=1)
    if count == 0 or updated == original:
        return False
    README_PATH.write_text(updated, encoding="utf-8")
    return True


def main() -> None:
    user = github_get(f"https://api.github.com/users/{USERNAME}")
    repos = github_get(
        f"https://api.github.com/users/{USERNAME}/repos?per_page=100&sort=updated"
    )
    languages = compute_languages(repos)
    synced_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for theme in ("dark", "light"):
        svg_content = render_telemetry_svg(theme, user, repos, languages, synced_at)
        (ASSETS_DIR / f"telemetry-{theme}.svg").write_text(svg_content, encoding="utf-8")

    table_md = build_repo_table(repos, synced_at)
    update_readme(table_md)
    print(f"Synced profile telemetry and repo list for @{USERNAME} at {synced_at}.")


if __name__ == "__main__":
    main()
