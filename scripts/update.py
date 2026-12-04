#!/usr/bin/env python3
"""Fetch the UK Hourly Pay vs. April 2027 National Living Wage dataset from
jobsdato.com and regenerate data/uk-hourly-pay-2027.json,
data/uk-hourly-pay-2027.csv, and README.md.

Zero third-party dependencies (Python 3.11+ standard library only).
"""

from __future__ import annotations

import csv
import datetime as dt
import io
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
JSON_PATH = DATA_DIR / "uk-hourly-pay-2027.json"
CSV_PATH = DATA_DIR / "uk-hourly-pay-2027.csv"
README_PATH = ROOT / "README.md"

BASE_URL = "https://jobsdato.com"
PAGE_URL = f"{BASE_URL}/data/uk-hourly-pay-2027"
API_URL = f"{BASE_URL}/api/public/uk-hourly-pay-2027"
CSV_URL = f"{BASE_URL}/data/uk-hourly-pay-2027.csv"
REPO_URL = "https://github.com/urbanodx/uk-hourly-pay-2027-data"
RAW_BASE = "https://raw.githubusercontent.com/urbanodx/uk-hourly-pay-2027-data/pro"
CC_BY_URL = "https://creativecommons.org/licenses/by/4.0/"
GOVUK_URL = "https://www.gov.uk/national-minimum-wage-rates"
USER_AGENT = f"urbanodx-uk-hourly-pay-2027-data/1.0 (+{REPO_URL})"

REQUEST_TIMEOUT = 30
EXPECTED_CSV_HEADER = [
    "section",
    "slug",
    "name",
    "active",
    "at_or_above_13_21",
    "share_at_or_above_13_21",
    "median_gbp_hour",
    "min_gbp_hour",
    "max_gbp_hour",
]


def clean_text(value: str) -> str:
    text = (value or "").strip()
    text = text.replace("\u2014", " - ").replace("\u2013", "-")
    return re.sub(r"\s+", " ", text).strip()


def md_escape(value: str) -> str:
    return clean_text(value).replace("|", "\\|").replace("[", "\\[").replace("]", "\\]")


def fmt_int(value: Any) -> str:
    return f"{int(value):,}"


def fmt_pct(value: Any) -> str:
    return f"{float(value):.1f}%"


def fmt_gbp(value: Any) -> str:
    return f"£{float(value):.2f}"


def parse_generated_date(iso_ts: str) -> str:
    raw = (iso_ts or "").strip()
    if not raw:
        return "unknown date"
    try:
        parsed = dt.datetime.fromisoformat(raw.replace("Z", "+00:00"))
        return f"{parsed.day} {parsed.strftime('%B %Y')}"
    except ValueError:
        return raw


def parse_iso_date(raw: str) -> str:
    text = (raw or "").strip()
    if not text:
        return ""
    try:
        parsed = dt.date.fromisoformat(text[:10])
        return f"{parsed.day} {parsed.strftime('%B %Y')}"
    except ValueError:
        return clean_text(text)


def http_get(url: str, accept: str) -> bytes:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": accept,
        },
        method="GET",
    )
    try:
        with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT) as resp:
            if resp.status != 200:
                raise RuntimeError(f"Unexpected HTTP {resp.status} for {url}")
            return resp.read()
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"HTTP {exc.code} fetching {url}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Network error fetching {url}: {exc.reason}") from exc


def validate_json(payload: Any) -> dict[str, Any]:
    if not isinstance(payload, dict):
        raise ValueError("JSON root must be an object")
    required = (
        "generated_at",
        "nlw_2027_gbp",
        "rate_18_20_2027_gbp",
        "effective_date",
        "totals",
        "by_employer",
        "by_role",
        "by_city",
    )
    for key in required:
        if key not in payload:
            raise ValueError(f"Missing required JSON key: {key}")
    totals = payload["totals"]
    if not isinstance(totals, dict) or int(totals.get("active", 0)) <= 0:
        raise ValueError(f"Invalid totals.active count: {totals!r}")
    for table_key in ("by_employer", "by_role", "by_city"):
        rows = payload.get(table_key)
        if not isinstance(rows, list) or not rows:
            raise ValueError(f"Expected non-empty list for {table_key}")
    return payload


def validate_csv(raw_csv: str) -> str:
    normalized = raw_csv.replace("\r\n", "\n").replace("\r", "\n").strip()
    if not normalized:
        raise ValueError("CSV response is empty")
    rows = list(csv.reader(io.StringIO(normalized)))
    if len(rows) < 2:
        raise ValueError("CSV response has no data rows")
    if rows[0] != EXPECTED_CSV_HEADER:
        raise ValueError(f"Unexpected CSV header: {rows[0]!r}")
    return normalized + "\n"


def load_existing_json() -> dict[str, Any] | None:
    if not JSON_PATH.exists():
        return None
    try:
        data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else None
    except (OSError, json.JSONDecodeError):
        return None


def strip_volatile_fields(payload: dict[str, Any]) -> dict[str, Any]:
    return {k: v for k, v in payload.items() if k != "generated_at"}


def find_by_slug(rows: list[dict[str, Any]], slug: str) -> dict[str, Any] | None:
    for row in rows:
        if row.get("slug") == slug:
            return row
    return None


def render_readme(payload: dict[str, Any]) -> str:
    generated_at = clean_text(str(payload["generated_at"]))
    generated_date = parse_generated_date(generated_at)
    nlw = float(payload["nlw_2027_gbp"])
    rate_18_20 = float(payload["rate_18_20_2027_gbp"])
    effective_date = parse_iso_date(str(payload["effective_date"]))
    primary_source = clean_text(str(payload.get("primary_source") or GOVUK_URL))

    totals = payload["totals"]
    by_employer: list[dict[str, Any]] = payload["by_employer"]
    by_role: list[dict[str, Any]] = payload["by_role"]
    by_city: list[dict[str, Any]] = payload["by_city"]
    notes: list[str] = [clean_text(str(n)) for n in (payload.get("notes") or []) if str(n).strip()]

    active_total = int(totals["active"])
    at_or_above = int(totals["at_or_above_nlw"])
    share_nlw = float(totals["share_at_or_above_nlw"])
    share_max_nlw = float(totals["share_max_at_or_above_nlw"])
    share_18_20 = float(totals["share_at_or_above_18_20"])
    employers_count = int(totals["employers_count"])

    retail_row = find_by_slug(by_role, "retail")
    healthcare_row = find_by_slug(by_role, "healthcare")
    customer_support_row = find_by_slug(by_role, "customer-support")
    care_row = find_by_slug(by_role, "social-care")

    spotlight_slugs = ("asda", "b-q", "nandos", "bupa", "moto-hospitality")
    spotlight_parts: list[str] = []
    for slug in spotlight_slugs:
        row = find_by_slug(by_employer, slug)
        if row:
            spotlight_parts.append(
                f"{clean_text(str(row['name']))} ({fmt_pct(row['share_at_or_above_nlw'])} of {fmt_int(row['active'])}, median {fmt_gbp(row['median_gbp_hour'])})"
            )

    year = generated_at[:4] if len(generated_at) >= 4 and generated_at[:4].isdigit() else "2026"
    iso_day = generated_at[:10] if len(generated_at) >= 10 else "latest"

    lines: list[str] = [
        f"# UK Hourly Pay vs. April 2027 National Living Wage ({fmt_gbp(nlw)}/hr) Open Dataset",
        "",
        (
            "A daily-updated open dataset comparing advertised starting hourly wages in active UK GBP "
            f"job ads against the **{fmt_gbp(nlw)}/hr** National Living Wage (age 21+) taking effect on "
            f"**{effective_date}** (and **{fmt_gbp(rate_18_20)}/hr** for ages 18 to 20). Published by "
            f"[RoleFinder (jobsdato.com)]({PAGE_URL}) under **CC BY 4.0**."
        ),
        "",
        "## Latest Snapshot",
        "",
        f"- **Snapshot date:** {generated_date} (`{generated_at}`)",
        f"- **Active UK hourly GBP ads counted:** {fmt_int(active_total)} across {fmt_int(employers_count)} employers",
        (
            f"- **Starting at {fmt_gbp(nlw)}/hr or more (April 2027 NLW):** **{fmt_pct(share_nlw)}** "
            f"({fmt_int(at_or_above)} of {fmt_int(active_total)} roles)"
        ),
        (
            f"- **Top of pay range reaching {fmt_gbp(nlw)}/hr+:** {fmt_pct(share_max_nlw)} "
            f"({fmt_int(totals['max_at_or_above_nlw'])} roles)"
        ),
        (
            f"- **Starting at {fmt_gbp(rate_18_20)}/hr+ (April 2027 age 18 to 20 rate):** "
            f"{fmt_pct(share_18_20)} ({fmt_int(totals['at_or_above_18_20'])} roles)"
        ),
        (
            f"- **Starting hourly pay distribution:** median **{fmt_gbp(totals['p50_gbp_hour'])}/hr** "
            f"(25th to 75th percentile: {fmt_gbp(totals['p25_gbp_hour'])} to {fmt_gbp(totals['p75_gbp_hour'])}; "
            f"min {fmt_gbp(totals['min_gbp_hour'])}, max {fmt_gbp(totals['max_gbp_hour'])})"
        ),
    ]

    if retail_row:
        below_retail = 100.0 - float(retail_row["share_at_or_above_nlw"])
        lines.append(
            f"- **Retail and Hospitality gap:** only **{fmt_pct(retail_row['share_at_or_above_nlw'])}** "
            f"({fmt_int(retail_row['at_or_above_nlw'])} of {fmt_int(retail_row['active'])}, median "
            f"{fmt_gbp(retail_row['median_gbp_hour'])}/hr) currently start at {fmt_gbp(nlw)}/hr or above "
            f"({below_retail:.1f}% start below the April 2027 floor)"
        )
    if healthcare_row and customer_support_row and care_row:
        lines.append(
            f"- **Sector contrast:** Healthcare is at **{fmt_pct(healthcare_row['share_at_or_above_nlw'])}** "
            f"({fmt_int(healthcare_row['active'])} roles, median {fmt_gbp(healthcare_row['median_gbp_hour'])}), "
            f"while Care and Social Work sits at **{fmt_pct(care_row['share_at_or_above_nlw'])}** "
            f"({fmt_int(care_row['active'])} roles) and Customer Support at **{fmt_pct(customer_support_row['share_at_or_above_nlw'])}** "
            f"({fmt_int(customer_support_row['active'])} roles)"
        )
    if spotlight_parts:
        lines.append(f"- **Major high-volume consumer employers:** {', '.join(spotlight_parts)}")

    lines.extend(
        [
            f"- **Live interactive page & tables:** [{PAGE_URL}]({PAGE_URL})",
            f"- **Direct live JSON API (no auth):** [{API_URL}]({API_URL})",
            f"- **Direct live CSV export:** [{CSV_URL}]({CSV_URL})",
            "",
            "## Files",
            "",
            "- [data/uk-hourly-pay-2027.csv](data/uk-hourly-pay-2027.csv): UTF-8 CSV combining total, employer, role, and city slices",
            "- [data/uk-hourly-pay-2027.json](data/uk-hourly-pay-2027.json): structured JSON snapshot with percentile totals, tables, and methodology notes",
            "- [scripts/update.py](scripts/update.py): stdlib-only Python updater run automatically every day at 07:15 UTC (skips commits when underlying data is unchanged)",
            "",
            "## By Employer",
            "",
            (
                f"Top {len(by_employer)} UK employers with at least 5 active ads stating an explicit "
                "hourly GBP rate, sorted by hourly ad count."
            ),
            "",
            f"| Employer | Hourly ads | Start {fmt_gbp(nlw)}+ | Share {fmt_gbp(nlw)}+ | Median starting | Starting range |",
            "|---|---:|---:|---:|---:|---|",
        ]
    )

    for row in by_employer:
        name = md_escape(str(row["name"]))
        company_slug = clean_text(str(row.get("company_slug") or ""))
        label = f"[{name}]({BASE_URL}/companies/{company_slug})" if company_slug else name
        lines.append(
            f"| {label} | {fmt_int(row['active'])} | {fmt_int(row['at_or_above_nlw'])} | "
            f"{fmt_pct(row['share_at_or_above_nlw'])} | {fmt_gbp(row['median_gbp_hour'])} | "
            f"{fmt_gbp(row['min_gbp_hour'])} to {fmt_gbp(row['max_gbp_hour'])} |"
        )

    lines.extend(
        [
            "",
            "## By Role Category",
            "",
            (
                f"{len(by_role)} role categories with at least 5 qualifying UK hourly GBP ads, "
                "sorted by hourly ad count."
            ),
            "",
            f"| Role category | Hourly ads | Start {fmt_gbp(nlw)}+ | Share {fmt_gbp(nlw)}+ | Median starting | Starting range |",
            "|---|---:|---:|---:|---:|---|",
        ]
    )

    for row in by_role:
        lines.append(
            f"| {md_escape(str(row['name']))} | {fmt_int(row['active'])} | "
            f"{fmt_int(row['at_or_above_nlw'])} | {fmt_pct(row['share_at_or_above_nlw'])} | "
            f"{fmt_gbp(row['median_gbp_hour'])} | {fmt_gbp(row['min_gbp_hour'])} to {fmt_gbp(row['max_gbp_hour'])} |"
        )

    lines.extend(
        [
            "",
            "## By UK City",
            "",
            (
                f"Top {len(by_city)} UK cities with at least 5 qualifying UK hourly GBP ads, "
                "sorted by hourly ad count."
            ),
            "",
            f"| City | Hourly ads | Start {fmt_gbp(nlw)}+ | Share {fmt_gbp(nlw)}+ | Median starting | Starting range |",
            "|---|---:|---:|---:|---:|---|",
        ]
    )

    for row in by_city:
        name = md_escape(str(row["name"]))
        hub_slug = clean_text(str(row.get("hub_slug") or ""))
        label = f"[{name}]({BASE_URL}/jobs/{hub_slug})" if hub_slug else name
        lines.append(
            f"| {label} | {fmt_int(row['active'])} | {fmt_int(row['at_or_above_nlw'])} | "
            f"{fmt_pct(row['share_at_or_above_nlw'])} | {fmt_gbp(row['median_gbp_hour'])} | "
            f"{fmt_gbp(row['min_gbp_hour'])} to {fmt_gbp(row['max_gbp_hour'])} |"
        )

    lines.extend(
        [
            "",
            "## Methodology & Caveats",
            "",
        ]
    )
    for note in notes:
        lines.append(f"- {note}")
    lines.extend(
        [
            (
                "- **Statutory rate reference:** UK National Minimum Wage and National Living Wage rates "
                f"effective {effective_date} ({fmt_gbp(nlw)}/hr for age 21+, {fmt_gbp(rate_18_20)}/hr for "
                f"ages 18 to 20) are sourced from [GOV.UK]({primary_source})."
            ),
            (
                "- **Apprenticeships and under-21 rates:** Employers hiring apprentices or under-21 "
                "tutors/trainees legally advertise lower statutory hourly bands (around £8.00/hr), "
                "which explains sub-£10.00 medians at training and tutoring employers."
            ),
            (
                "- **Composition effect:** Agency healthcare postings carry higher hourly rates and "
                "pull the headline UK average upward; compare sector and employer tables directly "
                "when assessing retail, hospitality, care, or customer-support pay readiness."
            ),
            "",
            "## Data Schema",
            "",
            "### `data/uk-hourly-pay-2027.csv`",
            "",
            "| Column | Type | Description |",
            "|---|---|---|",
            "| `section` | string | Slice type: `total`, `employer`, `role`, or `city` |",
            "| `slug` | string | Stable machine identifier for the row |",
            "| `name` | string | Human-readable label |",
            "| `active` | integer | Active UK job ads stating an explicit hourly GBP wage |",
            "| `at_or_above_13_21` | integer | Active hourly ads with starting pay >= £13.21/hr |",
            "| `share_at_or_above_13_21` | float | Percentage of `active` starting at >= £13.21/hr (1 decimal place) |",
            "| `median_gbp_hour` | float | Median advertised starting hourly pay in GBP |",
            "| `min_gbp_hour` | float | Lowest advertised starting hourly pay in GBP in the slice |",
            "| `max_gbp_hour` | float | Highest advertised starting hourly pay in GBP in the slice |",
            "",
            "## Using the Data",
            "",
            "### Download CSV or JSON directly",
            "",
            "```bash",
            f"curl -sSLO {RAW_BASE}/data/uk-hourly-pay-2027.csv",
            f"curl -sSLO {RAW_BASE}/data/uk-hourly-pay-2027.json",
            "```",
            "",
            "### Query with Python (stdlib only)",
            "",
            "```python",
            "import csv, urllib.request",
            "",
            f'url = "{RAW_BASE}/data/uk-hourly-pay-2027.csv"',
            'lines = urllib.request.urlopen(url).read().decode("utf-8").splitlines()',
            "employers = [r for r in csv.DictReader(lines) if r['section'] == 'employer']",
            "for r in employers[:10]:",
            '    print(f"{r[\'name\']:28s} {float(r[\'share_at_or_above_13_21\']):5.1f}% >= £13.21  median £{float(r[\'median_gbp_hour\']):.2f}  (n={int(r[\'active\'])})")',
            "```",
            "",
            "### Query with DuckDB",
            "",
            "```sql",
            "SELECT name, active, at_or_above_13_21, share_at_or_above_13_21, median_gbp_hour",
            f"FROM read_csv_auto('{RAW_BASE}/data/uk-hourly-pay-2027.csv')",
            "WHERE section = 'role'",
            "ORDER BY share_at_or_above_13_21 ASC;",
            "```",
            "",
            "### Query with jq",
            "",
            "```bash",
            f"curl -sS {RAW_BASE}/data/uk-hourly-pay-2027.json | \\",
            '  jq -r \'.by_employer[:10][] | "\\(.share_at_or_above_nlw)%\\t£\\(.median_gbp_hour)\\t\\(.active)\\t\\(.name)"\'',
            "```",
            "",
            "## Citation & License",
            "",
            (
                "This dataset and repository are licensed under the "
                f"[Creative Commons Attribution 4.0 International (CC BY 4.0)]({CC_BY_URL}) "
                "license (see [LICENSE](LICENSE)). You are free to share, chart, analyze, and "
                "adapt the data for any purpose, including journalism and commercial research, "
                f"with attribution linking to [RoleFinder ({PAGE_URL})]({PAGE_URL})."
            ),
            "",
            "Suggested attribution line:",
            "",
            "```text",
            f"Source: RoleFinder UK Hourly Pay vs. April 2027 National Living Wage dataset ({PAGE_URL}), snapshot {iso_day}, CC BY 4.0.",
            "```",
            "",
            "BibTeX:",
            "",
            "```bibtex",
            "@dataset{rolefinder_uk_hourly_pay_2027,",
            "  author       = {{RoleFinder (jobsdato.com)}},",
            "  title        = {{UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset}},",
            f"  year         = {{{year}}},",
            f"  version      = {{{iso_day}}},",
            "  publisher    = {RoleFinder},",
            f"  url          = {{{PAGE_URL}}},",
            "  license      = {CC-BY-4.0}",
            "}",
            "```",
            "",
        ]
    )

    rendered = "\n".join(lines)
    if "\u2014" in rendered or "\u2013" in rendered:
        raise ValueError("Rendered README contains disallowed em or en dash")
    return rendered


def main() -> int:
    json_bytes = http_get(API_URL, accept="application/json")
    csv_bytes = http_get(CSV_URL, accept="text/csv,text/plain,*/*")

    payload = validate_json(json.loads(json_bytes.decode("utf-8")))
    csv_text = validate_csv(csv_bytes.decode("utf-8"))

    existing_json = load_existing_json()
    existing_csv = CSV_PATH.read_text(encoding="utf-8") if CSV_PATH.exists() else None

    if (
        existing_json is not None
        and existing_csv == csv_text
        and strip_volatile_fields(existing_json) == strip_volatile_fields(payload)
        and isinstance(existing_json.get("generated_at"), str)
    ):
        payload["generated_at"] = existing_json["generated_at"]

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    new_json_text = json.dumps(payload, indent=2, ensure_ascii=False) + "\n"
    new_readme_text = render_readme(payload)

    if not JSON_PATH.exists() or JSON_PATH.read_text(encoding="utf-8") != new_json_text:
        JSON_PATH.write_text(new_json_text, encoding="utf-8")
    if existing_csv != csv_text:
        CSV_PATH.write_text(csv_text, encoding="utf-8")
    if not README_PATH.exists() or README_PATH.read_text(encoding="utf-8") != new_readme_text:
        README_PATH.write_text(new_readme_text, encoding="utf-8")

    totals = payload["totals"]
    print(
        f"Updated UK hourly pay 2027 snapshot ({payload['generated_at']}): "
        f"{int(totals['active']):,} active ads across {int(totals['employers_count']):,} employers, "
        f"{float(totals['share_at_or_above_nlw']):.1f}% >= £{float(payload['nlw_2027_gbp']):.2f}/hr."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
