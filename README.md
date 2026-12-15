# UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset

A daily-updated open dataset comparing advertised starting hourly wages in active UK GBP job ads against the **£13.21/hr** National Living Wage (age 21+) taking effect on **1 April 2027** (and **£11.27/hr** for ages 18 to 20). Published by [RoleFinder (jobsdato.com)](https://jobsdato.com/data/uk-hourly-pay-2027) under **CC BY 4.0**.

## Latest Snapshot

- **Snapshot date:** 15 December 2026 (`2026-12-15T02:18:24Z`)
- **Active UK hourly GBP ads counted:** 2,282 across 126 employers
- **Starting at £13.21/hr or more (April 2027 NLW):** **62.9%** (1,436 of 2,282 roles)
- **Top of pay range reaching £13.21/hr+:** 65.2% (1,489 roles)
- **Starting at £11.27/hr+ (April 2027 age 18 to 20 rate):** 97.5% (2,226 roles)
- **Starting hourly pay distribution:** median **£13.56/hr** (25th to 75th percentile: £13.04 to £14.34; min £5.00, max £92.05)
- **Retail and Hospitality gap:** only **30.2%** (144 of 477, median £13.00/hr) currently start at £13.21/hr or above (69.8% start below the April 2027 floor)
- **Sector contrast:** Healthcare is at **59.2%** (76 roles, median £13.70), while Care and Social Work sits at **64.3%** (140 roles) and Customer Support at **29.7%** (91 roles)
- **Major high-volume consumer employers:** Asda (28.8% of 146, median £13.10), B&Q (33.7% of 92, median £13.10), Nando’s (24.1% of 79, median £12.90), Bupa (48.3% of 89, median £13.20), Moto Hospitality (17.4% of 23, median £12.90)
- **Live interactive page & tables:** [https://jobsdato.com/data/uk-hourly-pay-2027](https://jobsdato.com/data/uk-hourly-pay-2027)
- **Direct live JSON API (no auth):** [https://jobsdato.com/api/public/uk-hourly-pay-2027](https://jobsdato.com/api/public/uk-hourly-pay-2027)
- **Direct live CSV export:** [https://jobsdato.com/data/uk-hourly-pay-2027.csv](https://jobsdato.com/data/uk-hourly-pay-2027.csv)

## Files

- [data/uk-hourly-pay-2027.csv](data/uk-hourly-pay-2027.csv): UTF-8 CSV combining total, employer, role, and city slices
- [data/uk-hourly-pay-2027.json](data/uk-hourly-pay-2027.json): structured JSON snapshot with percentile totals, tables, and methodology notes
- [scripts/update.py](scripts/update.py): stdlib-only Python updater run automatically every day at 07:15 UTC (skips commits when underlying data is unchanged)

## By Employer

Top 25 UK employers with at least 5 active ads stating an explicit hourly GBP rate, sorted by hourly ad count.

| Employer | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| [Royal Mail](https://jobsdato.com/companies/royal-mail) | 343 | 326 | 95.0% | £13.68 | £12.71 to £16.24 |
| [Tesco](https://jobsdato.com/companies/tesco) | 146 | 146 | 100.0% | £13.70 | £13.28 to £15.59 |
| [Asda](https://jobsdato.com/companies/asda) | 146 | 42 | 28.8% | £13.10 | £13.00 to £16.64 |
| [Co-op Group](https://jobsdato.com/companies/co-op-group) | 125 | 68 | 54.4% | £13.24 | £13.04 to £17.02 |
| [DCK Group](https://jobsdato.com/companies/dck-group) | 115 | 13 | 11.3% | £12.71 | £12.71 to £14.71 |
| [B&Q](https://jobsdato.com/companies/b-q) | 92 | 31 | 33.7% | £13.10 | £13.00 to £15.57 |
| [Bupa](https://jobsdato.com/companies/bupa) | 89 | 43 | 48.3% | £13.20 | £12.75 to £61.25 |
| [Nando’s](https://jobsdato.com/companies/nandos) | 79 | 19 | 24.1% | £12.90 | £8.20 to £14.00 |
| [Sanctuary Housing Association](https://jobsdato.com/companies/sanctuary-housing-association) | 73 | 61 | 83.6% | £13.45 | £12.71 to £21.69 |
| [Nuffield Health](https://jobsdato.com/companies/nuffield-health) | 70 | 27 | 38.6% | £13.10 | £12.84 to £33.00 |
| [Priory Group](https://jobsdato.com/companies/priory-group) | 69 | 65 | 94.2% | £13.45 | £12.71 to £92.05 |
| [Pret A Manger](https://jobsdato.com/companies/pret-a-manger) | 50 | 42 | 84.0% | £14.10 | £12.80 to £15.10 |
| [Circle Health](https://jobsdato.com/companies/circle-health) | 42 | 20 | 47.6% | £13.00 | £12.30 to £35.00 |
| [Hilton Worldwide Holdings](https://jobsdato.com/companies/hilton-worldwide-holdings) | 36 | 19 | 52.8% | £13.26 | £12.71 to £15.00 |
| [Biffa](https://jobsdato.com/companies/biffa) | 35 | 34 | 97.1% | £16.87 | £12.71 to £22.13 |
| [Busy Bees Nurseries](https://jobsdato.com/companies/busy-bees-nurseries) | 34 | 16 | 47.1% | £12.82 | £12.75 to £17.37 |
| [G4S](https://jobsdato.com/companies/g4s) | 34 | 14 | 41.2% | £12.92 | £12.71 to £15.38 |
| [Stagecoach](https://jobsdato.com/companies/stagecoach) | 32 | 30 | 93.8% | £15.50 | £12.21 to £25.73 |
| [David Lloyd](https://jobsdato.com/companies/david-lloyd) | 31 | 26 | 83.9% | £14.00 | £13.00 to £20.00 |
| [Explore Learning](https://jobsdato.com/companies/explore-learning) | 28 | 0 | 0.0% | £8.40 | £8.00 to £8.40 |
| [ABM UK](https://jobsdato.com/companies/abm-uk) | 23 | 18 | 78.3% | £13.75 | £12.71 to £17.66 |
| [Moto Hospitality](https://jobsdato.com/companies/moto-hospitality) | 23 | 4 | 17.4% | £12.90 | £12.90 to £14.90 |
| [Arriva](https://jobsdato.com/companies/arriva) | 22 | 18 | 81.8% | £14.50 | £12.71 to £29.00 |
| [EMED Group](https://jobsdato.com/companies/emed-group) | 22 | 4 | 18.2% | £12.71 | £12.71 to £15.02 |
| [Travelex](https://jobsdato.com/companies/travelex) | 21 | 21 | 100.0% | £13.50 | £13.50 to £14.00 |

## By Role Category

16 role categories with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| Role category | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| Driver | 503 | 444 | 88.3% | £13.68 | £5.00 to £21.40 |
| Retail and Hospitality | 477 | 144 | 30.2% | £13.00 | £8.00 to £17.30 |
| Care and Social Work | 140 | 90 | 64.3% | £13.30 | £12.71 to £39.50 |
| Sales | 116 | 6 | 5.2% | £12.71 | £8.84 to £15.45 |
| Cleaning and Housekeeping | 101 | 39 | 38.6% | £13.00 | £10.85 to £17.66 |
| Customer Support | 91 | 27 | 29.7% | £13.10 | £12.71 to £15.07 |
| Teaching and Education | 80 | 35 | 43.8% | £12.75 | £8.00 to £50.00 |
| Healthcare | 76 | 45 | 59.2% | £13.70 | £12.71 to £65.00 |
| Technician and Trades | 51 | 49 | 96.1% | £17.50 | £9.68 to £24.00 |
| Administrative | 50 | 18 | 36.0% | £13.10 | £8.00 to £37.50 |
| Internship | 45 | 14 | 31.1% | £12.71 | £8.00 to £16.00 |
| Warehouse | 36 | 18 | 50.0% | £13.21 | £12.71 to £15.55 |
| Nursing | 31 | 30 | 96.8% | £20.13 | £12.95 to £35.20 |
| Finance and Accounting | 12 | 12 | 100.0% | £22.50 | £13.71 to £22.50 |
| Manufacturing and Production | 5 | 4 | 80.0% | £14.00 | £12.21 to £16.20 |
| Operations and Supply Chain | 5 | 4 | 80.0% | £16.57 | £9.00 to £35.88 |

## By UK City

Top 20 UK cities with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| City | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| [London](https://jobsdato.com/jobs/london) | 175 | 150 | 85.7% | £14.41 | £8.40 to £65.00 |
| [Glasgow](https://jobsdato.com/jobs/glasgow) | 43 | 24 | 55.8% | £13.28 | £8.00 to £22.00 |
| [Edinburgh](https://jobsdato.com/jobs/edinburgh) | 42 | 21 | 50.0% | £13.21 | £12.71 to £17.00 |
| [Manchester](https://jobsdato.com/jobs/manchester) | 37 | 24 | 64.9% | £13.68 | £8.00 to £19.06 |
| [Bristol](https://jobsdato.com/jobs/bristol) | 36 | 26 | 72.2% | £13.64 | £12.71 to £21.50 |
| [Birmingham](https://jobsdato.com/jobs/birmingham) | 30 | 18 | 60.0% | £13.27 | £12.71 to £25.00 |
| [Belfast](https://jobsdato.com/jobs/belfast) | 27 | 20 | 74.1% | £13.49 | £12.21 to £17.62 |
| [Leeds](https://jobsdato.com/jobs/leeds) | 24 | 16 | 66.7% | £13.68 | £8.40 to £37.00 |
| [Reading](https://jobsdato.com/jobs/reading) | 21 | 11 | 52.4% | £13.24 | £8.00 to £24.00 |
| [Cambridge](https://jobsdato.com/jobs/cambridge) | 20 | 12 | 60.0% | £13.28 | £12.81 to £39.00 |
| Oxford | 20 | 9 | 45.0% | £13.01 | £8.00 to £25.73 |
| Inverness | 12 | 7 | 58.3% | £13.41 | £11.56 to £20.48 |
| Leicester | 12 | 7 | 58.3% | £13.56 | £8.00 to £15.68 |
| Milton Keynes | 12 | 7 | 58.3% | £13.45 | £8.40 to £19.00 |
| Nottingham | 12 | 7 | 58.3% | £13.26 | £12.71 to £37.50 |
| Liverpool | 11 | 7 | 63.6% | £13.28 | £10.85 to £14.84 |
| Newtownabbey | 11 | 4 | 36.4% | £13.10 | £13.10 to £13.68 |
| Southampton | 10 | 8 | 80.0% | £13.49 | £12.71 to £14.48 |
| Exeter | 10 | 7 | 70.0% | £14.87 | £12.71 to £24.10 |
| Carlisle | 10 | 6 | 60.0% | £13.51 | £12.71 to £19.00 |

## Methodology & Caveats

- Counts open UK job ads on RoleFinder stating an explicit hourly wage in GBP with starting pay between £4.00 and £200.00 per hour.
- Compares starting hourly pay (min) against £13.21/hr, the UK National Living Wage for workers aged 21 and over from 1 April 2027 (£11.27/hr for ages 18 to 20). Source: https://www.gov.uk/national-minimum-wage-rates (checked 1 December 2026).
- Salaried-only roles (yearly pay) and job ads that do not state an hourly wage are excluded.
- Employer, role and city tables include groups with at least 5 qualifying UK hourly GBP ads. All qualifying ads are included in totals.
- **Statutory rate reference:** UK National Minimum Wage and National Living Wage rates effective 1 April 2027 (£13.21/hr for age 21+, £11.27/hr for ages 18 to 20) are sourced from [GOV.UK](https://www.gov.uk/national-minimum-wage-rates).
- **Apprenticeships and under-21 rates:** Employers hiring apprentices or under-21 tutors/trainees legally advertise lower statutory hourly bands (around £8.00/hr), which explains sub-£10.00 medians at training and tutoring employers.
- **Composition effect:** Agency healthcare postings carry higher hourly rates and pull the headline UK average upward; compare sector and employer tables directly when assessing retail, hospitality, care, or customer-support pay readiness.

## Data Schema

### `data/uk-hourly-pay-2027.csv`

| Column | Type | Description |
|---|---|---|
| `section` | string | Slice type: `total`, `employer`, `role`, or `city` |
| `slug` | string | Stable machine identifier for the row |
| `name` | string | Human-readable label |
| `active` | integer | Active UK job ads stating an explicit hourly GBP wage |
| `at_or_above_13_21` | integer | Active hourly ads with starting pay >= £13.21/hr |
| `share_at_or_above_13_21` | float | Percentage of `active` starting at >= £13.21/hr (1 decimal place) |
| `median_gbp_hour` | float | Median advertised starting hourly pay in GBP |
| `min_gbp_hour` | float | Lowest advertised starting hourly pay in GBP in the slice |
| `max_gbp_hour` | float | Highest advertised starting hourly pay in GBP in the slice |

## Using the Data

### Download CSV or JSON directly

```bash
curl -sSLO https://raw.githubusercontent.com/urbanodx/uk-hourly-pay-2027-data/pro/data/uk-hourly-pay-2027.csv
curl -sSLO https://raw.githubusercontent.com/urbanodx/uk-hourly-pay-2027-data/pro/data/uk-hourly-pay-2027.json
```

### Query with Python (stdlib only)

```python
import csv, urllib.request

url = "https://raw.githubusercontent.com/urbanodx/uk-hourly-pay-2027-data/pro/data/uk-hourly-pay-2027.csv"
lines = urllib.request.urlopen(url).read().decode("utf-8").splitlines()
employers = [r for r in csv.DictReader(lines) if r['section'] == 'employer']
for r in employers[:10]:
    print(f"{r['name']:28s} {float(r['share_at_or_above_13_21']):5.1f}% >= £13.21  median £{float(r['median_gbp_hour']):.2f}  (n={int(r['active'])})")
```

### Query with DuckDB

```sql
SELECT name, active, at_or_above_13_21, share_at_or_above_13_21, median_gbp_hour
FROM read_csv_auto('https://raw.githubusercontent.com/urbanodx/uk-hourly-pay-2027-data/pro/data/uk-hourly-pay-2027.csv')
WHERE section = 'role'
ORDER BY share_at_or_above_13_21 ASC;
```

### Query with jq

```bash
curl -sS https://raw.githubusercontent.com/urbanodx/uk-hourly-pay-2027-data/pro/data/uk-hourly-pay-2027.json | \
  jq -r '.by_employer[:10][] | "\(.share_at_or_above_nlw)%\t£\(.median_gbp_hour)\t\(.active)\t\(.name)"'
```

## Citation & License

This dataset and repository are licensed under the [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/) license (see [LICENSE](LICENSE)). You are free to share, chart, analyze, and adapt the data for any purpose, including journalism and commercial research, with attribution linking to [RoleFinder (https://jobsdato.com/data/uk-hourly-pay-2027)](https://jobsdato.com/data/uk-hourly-pay-2027).

Suggested attribution line:

```text
Source: RoleFinder UK Hourly Pay vs. April 2027 National Living Wage dataset (https://jobsdato.com/data/uk-hourly-pay-2027), snapshot 2026-12-15, CC BY 4.0.
```

BibTeX:

```bibtex
@dataset{rolefinder_uk_hourly_pay_2027,
  author       = {{RoleFinder (jobsdato.com)}},
  title        = {{UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset}},
  year         = {2026},
  version      = {2026-12-15},
  publisher    = {RoleFinder},
  url          = {https://jobsdato.com/data/uk-hourly-pay-2027},
  license      = {CC-BY-4.0}
}
```
