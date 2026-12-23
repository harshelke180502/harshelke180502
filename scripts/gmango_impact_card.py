"""Render assets/gmango-impact.svg from merged pull requests in the gmango-ai org.

Run daily by .github/workflows/profile-stats.yml. The org repos are private, so
this needs a token that can read them (GH_TOKEN). When the token cannot see the
org, the search returns zero PRs and the script keeps the last committed card
instead of overwriting it with zeros.
"""

import json
import os
import sys
import urllib.request
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from xml.sax.saxutils import escape

USER = "harshelke180502"
ORG = "gmango-ai"
OUT = Path(__file__).resolve().parent.parent / "assets" / "gmango-impact.svg"

AREAS = {
    "medKG": "AI backend: realtime voice relay, memory, latency telemetry",
    "playground": "Eval platform: LLM-as-judge, memory evals, WebRTC",
    "mobile": "Flutter app: voice reliability, network telemetry",
    "backend": "Core API: realtime relay offer and consult data",
    "shared-skills": "Agent skills: verify and real-LLM scoring",
}

QUERY = """
query($q: String!, $after: String) {
  search(query: $q, type: ISSUE, first: 100, after: $after) {
    issueCount
    pageInfo { hasNextPage endCursor }
    nodes {
      ... on PullRequest { additions deletions mergedAt repository { name } }
    }
  }
}
"""


def fetch_prs(token):
    prs, after = [], None
    q = f"org:{ORG} is:pr is:merged author:{USER}"
    while True:
        body = json.dumps({"query": QUERY, "variables": {"q": q, "after": after}}).encode()
        req = urllib.request.Request(
            "https://api.github.com/graphql",
            data=body,
            headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.load(resp)
        if "errors" in data:
            raise RuntimeError(data["errors"][0].get("message", "graphql error"))
        page = data["data"]["search"]
        prs.extend(n for n in page["nodes"] if n)
        if not page["pageInfo"]["hasNextPage"]:
            return prs
        after = page["pageInfo"]["endCursor"]


def fmt(n):
    return f"{n / 1000:.1f}k" if n >= 1000 else str(n)


def render(prs):
    by_repo = defaultdict(lambda: {"prs": 0, "add": 0, "del": 0})
    for p in prs:
        r = by_repo[p["repository"]["name"]]
        r["prs"] += 1
        r["add"] += p["additions"]
        r["del"] += p["deletions"]
    repos = sorted(by_repo.items(), key=lambda kv: -kv[1]["prs"])
    total = len(prs)
    adds = sum(r["add"] for _, r in repos)
    dels = sum(r["del"] for _, r in repos)
    months = sorted(p["mergedAt"][:7] for p in prs)
    since = datetime.strptime(months[0], "%Y-%m").strftime("%b %Y")
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    width, row_h, top = 820, 44, 176
    height = top + row_h * len(repos) + 40
    max_prs = max(r["prs"] for _, r in repos)
    bar_x, bar_w = 360, 240

    kpis = [
        (str(total), "PRs merged"),
        (str(len(repos)), "repos"),
        ("+" + fmt(adds), "lines added"),
        ("-" + fmt(dels), "lines removed"),
        (since, "shipping since"),
    ]
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="Gmango AI Health impact">',
        "<style>"
        ".t{font:600 20px 'Segoe UI',Ubuntu,sans-serif;fill:#70a5fd}"
        ".s{font:400 13px 'Segoe UI',Ubuntu,sans-serif;fill:#a9b1d6}"
        ".k{font:700 26px 'Segoe UI',Ubuntu,sans-serif;fill:#38bdae}"
        ".r{font:600 14px 'Segoe UI',Ubuntu,sans-serif;fill:#c0caf5}"
        ".n{font:600 13px 'Segoe UI',Ubuntu,sans-serif;fill:#bb9af7}"
        ".f{font:400 11px 'Segoe UI',Ubuntu,sans-serif;fill:#565f89}"
        "</style>",
        f'<rect width="{width}" height="{height}" rx="10" fill="#1a1b27"/>',
        '<text x="28" y="40" class="t">Gmango AI Health · production work</text>',
        '<text x="28" y="62" class="s">Merged pull requests across the AI backend, eval platform, '
        "mobile app and core API</text>",
    ]
    for i, (value, label) in enumerate(kpis):
        x = 28 + i * 156
        parts.append(f'<text x="{x}" y="112" class="k">{escape(value)}</text>')
        parts.append(f'<text x="{x}" y="134" class="s">{escape(label)}</text>')
    for i, (name, r) in enumerate(repos):
        y = top + i * row_h
        w = max(4, round(bar_w * r["prs"] / max_prs))
        area = AREAS.get(name, "")
        parts.append(f'<text x="28" y="{y + 4}" class="r">{escape(name)}</text>')
        parts.append(f'<text x="28" y="{y + 20}" class="f">{escape(area)}</text>')
        parts.append(f'<rect x="{bar_x}" y="{y - 8}" width="{bar_w}" height="12" rx="6" fill="#24283b"/>')
        parts.append(f'<rect x="{bar_x}" y="{y - 8}" width="{w}" height="12" rx="6" fill="#7aa2f7"/>')
        parts.append(
            f'<text x="{bar_x + bar_w + 16}" y="{y + 3}" class="n">'
            f'{r["prs"]} PR{"" if r["prs"] == 1 else "s"} · +{fmt(r["add"])}</text>'
        )
    parts.append(
        f'<text x="28" y="{height - 16}" class="f">Auto-refreshed daily from GitHub · updated {today}</text>'
    )
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def main():
    token = os.environ.get("GH_TOKEN")
    if not token:
        print("GH_TOKEN not set; keeping existing card")
        return 0
    try:
        prs = fetch_prs(token)
    except Exception as e:
        print(f"fetch failed ({type(e).__name__}); keeping existing card")
        return 0
    if not prs:
        print("token sees no merged org PRs; keeping existing card")
        return 0
    OUT.write_text(render(prs))
    print(f"wrote {OUT.name}: {len(prs)} PRs")
    return 0


if __name__ == "__main__":
    sys.exit(main())
