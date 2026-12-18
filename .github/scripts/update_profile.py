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
FALLBACK_COLORS = ["#38BDF8", "#818CF8", "#2DD4BF", "#F59E0B", "#F472B6"]

THEMES = {
    "dark": {
        "bg": "#070C17",
        "panel": "#0F172A",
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


def compute_languages(repos: list[dict]) -> tuple[list[tuple[str, int, float, str]], int]:
    """Aggregate byte counts across non-fork, non-profile repositories."""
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

    grand_total = sum(totals.values())
    denom = grand_total or 1
    ranked = sorted(totals.items(), key=lambda item: item[1], reverse=True)[:5]
    result: list[tuple[str, int, float, str]] = []
    for idx, (lang, count) in enumerate(ranked):
        pct = round((count / denom) * 100, 1)
        color = LANG_COLORS.get(lang, FALLBACK_COLORS[idx % len(FALLBACK_COLORS)])
        result.append((lang, count, pct, color))
    return result, grand_total


def render_telemetry_svg(
    theme_name: str,
    repos: list[dict],
    languages: list[tuple[str, int, float, str]],
    total_bytes: int,
    synced_at: str,
) -> str:
    """Render a 900px-native dark or light engineering telemetry SVG card."""
    t = THEMES[theme_name]
    shipped = [r for r in repos if not r.get("fork") and r.get("name") != USERNAME]
    code_kb = max(1, round(total_bytes / 1024))
    primary_lang = languages[0][0] if languages else "Python"
    primary_pct = f"{languages[0][2]:.0f}%" if languages else "100%"
    lang_count = len(languages)

    bar_width = 380.0
    total_pct = sum(item[2] for item in languages) or 100.0
    cursor_x = 0.0
    bar_segments = []
    for lang, _, pct, color in languages:
        seg_w = max((pct / total_pct) * bar_width, 4.0)
        bar_segments.append(
            f'<rect x="{cursor_x:.1f}" y="0" width="{seg_w:.1f}" height="10" fill="{color}"/>'
        )
        cursor_x += seg_w

    legend_items = []
    for idx, (lang, _, pct, color) in enumerate(languages):
        col = idx % 2
        row = idx // 2
        lx = col * 195
        ly = row * 24
        safe_lang = html.escape(lang)
        legend_items.append(
            f'<g transform="translate({lx}, {ly})">'
            f'<circle cx="5" cy="5" r="4.5" fill="{color}"/>'
            f'<text x="15" y="9" fill="{t["text"]}" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, sans-serif" font-size="12" font-weight="600">{safe_lang}</text>'
            f'<text x="175" y="9" text-anchor="end" fill="{t["muted"]}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11.5">{pct:.1f}%</text>'
            f"</g>"
        )

    metrics = [
        ("Shipped Systems", str(len(shipped)), "#38BDF8"),
        ("Codebase Size", f"{code_kb} KB", "#818CF8"),
        ("Primary Stack", f"{primary_lang} {primary_pct}", "#2DD4BF"),
        ("Languages", str(lang_count), "#F59E0B"),
    ]
    metric_cards = []
    for idx, (label, val, accent) in enumerate(metrics):
        col = idx % 2
        row = idx // 2
        mx = col * 204
        my = row * 56
        val_size = "16" if len(val) > 8 else "19"
        metric_cards.append(
            f'<g transform="translate({mx}, {my})">'
            f'<rect x="0" y="0" width="192" height="48" rx="8" fill="{t["panel"]}" stroke="{t["border"]}" stroke-width="1"/>'
            f'<rect x="0" y="0" width="3.5" height="48" rx="1.75" fill="{accent}"/>'
            f'<text x="14" y="23" fill="{t["title"]}" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, sans-serif" font-size="{val_size}" font-weight="700">{html.escape(val)}</text>'
            f'<text x="14" y="39" fill="{t["muted"]}" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, sans-serif" font-size="10.5" font-weight="500">{html.escape(label)}</text>'
            f"</g>"
        )

    return f"""<svg width="100%" viewBox="0 0 900 206" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="GitHub Telemetry">
  <defs>
    <clipPath id="barClip_{theme_name}">
      <rect x="0" y="0" width="380" height="10" rx="5"/>
    </clipPath>
  </defs>
  <rect x="2" y="2" width="896" height="202" rx="14" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1.1"/>

  <!-- Left Panel: Engineering Output -->
  <text x="26" y="32" fill="{t["accent"]}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5" font-weight="700" letter-spacing="0.8">LIVE ENGINEERING TELEMETRY</text>
  <text x="26" y="52" fill="{t["title"]}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="16" font-weight="700">Repository &amp; Codebase Output</text>

  <g transform="translate(26, 68)">
    {"".join(metric_cards)}
  </g>
  <text x="26" y="188" fill="{t["muted"]}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10">Synced: {html.escape(synced_at)}</text>

  <!-- Divider -->
  <line x1="454" y1="22" x2="454" y2="184" stroke="{t["border"]}" stroke-width="1"/>

  <!-- Right Panel: Language Share -->
  <text x="482" y="32" fill="{t["accent"]}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5" font-weight="700" letter-spacing="0.8">CODEBASE COMPOSITION</text>
  <text x="482" y="52" fill="{t["title"]}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="16" font-weight="700">Language Byte Share (API Live)</text>

  <g transform="translate(482, 74)">
    <rect x="0" y="0" width="380" height="10" rx="5" fill="{t["track"]}"/>
    <g clip-path="url(#barClip_{theme_name})">
      {"".join(bar_segments)}
    </g>
  </g>

  <g transform="translate(482, 102)">
    {"".join(legend_items)}
  </g>
</svg>
"""


def build_repo_table(repos: list[dict], synced_at: str) -> str:
    """Build a Markdown table of active non-profile repositories."""
    rows = [
        "| Repository | Domain & Summary | Stack | Updated |",
        "| :--- | :--- | :---: | :---: |",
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
        updated = repo.get("updated_at", "")[:10]
        rows.append(
            f"| [**{name}**]({url}) | {desc} | `{lang}` | `{updated}` |"
        )
    rows.append("")
    rows.append(f"<sub>Auto-synced via GitHub Actions on `{synced_at}`</sub>")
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
    repos = github_get(
        f"https://api.github.com/users/{USERNAME}/repos?per_page=100&sort=updated"
    )
    languages, total_bytes = compute_languages(repos)
    synced_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for theme in ("dark", "light"):
        svg_content = render_telemetry_svg(
            theme, repos, languages, total_bytes, synced_at
        )
        (ASSETS_DIR / f"stats-{theme}.svg").write_text(svg_content, encoding="utf-8")

    table_md = build_repo_table(repos, synced_at)
    update_readme(table_md)
    print(f"Synced profile telemetry and repo list for @{USERNAME} at {synced_at}.")


if __name__ == "__main__":
    main()
