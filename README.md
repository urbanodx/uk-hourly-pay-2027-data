# UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset

A daily-updated open dataset comparing advertised starting hourly wages in active UK GBP job ads against the **£13.21/hr** National Living Wage (age 21+) taking effect on **1 April 2027** (and **£11.27/hr** for ages 18 to 20). Published by [RoleFinder (jobsdato.com)](https://jobsdato.com/data/uk-hourly-pay-2027) under **CC BY 4.0**.

## Latest Snapshot

- **Snapshot date:** 15 December 2026 (`2026-12-15T23:46:39Z`)
- **Active UK hourly GBP ads counted:** 2,456 across 128 employers
- **Starting at £13.21/hr or more (April 2027 NLW):** **63.3%** (1,555 of 2,456 roles)
- **Top of pay range reaching £13.21/hr+:** 65.6% (1,612 roles)
- **Starting at £11.27/hr+ (April 2027 age 18 to 20 rate):** 97.6% (2,396 roles)
- **Starting hourly pay distribution:** median **£13.64/hr** (25th to 75th percentile: £13.04 to £14.39; min £5.00, max £92.05)
- **Retail and Hospitality gap:** only **31.2%** (153 of 490, median £13.00/hr) currently start at £13.21/hr or above (68.8% start below the April 2027 floor)
- **Sector contrast:** Healthcare is at **56.6%** (83 roles, median £13.70), while Care and Social Work sits at **66.2%** (151 roles) and Customer Support at **32.4%** (111 roles)
- **Major high-volume consumer employers:** Asda (32.1% of 165, median £13.10), B&Q (35.5% of 110, median £13.10), Nando’s (24.4% of 82, median £12.90), Bupa (47.5% of 99, median £13.10)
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
| [Royal Mail](https://jobsdato.com/companies/royal-mail) | 381 | 361 | 94.8% | £13.68 | £12.71 to £16.24 |
| [Asda](https://jobsdato.com/companies/asda) | 165 | 53 | 32.1% | £13.10 | £13.00 to £16.64 |
| [Tesco](https://jobsdato.com/companies/tesco) | 155 | 155 | 100.0% | £13.70 | £13.28 to £15.59 |
| [Co-op Group](https://jobsdato.com/companies/co-op-group) | 117 | 67 | 57.3% | £13.24 | £13.04 to £15.27 |
| [DCK Group](https://jobsdato.com/companies/dck-group) | 111 | 12 | 10.8% | £12.71 | £12.71 to £14.71 |
| [B&Q](https://jobsdato.com/companies/b-q) | 110 | 39 | 35.5% | £13.10 | £13.00 to £15.57 |
| [Bupa](https://jobsdato.com/companies/bupa) | 99 | 47 | 47.5% | £13.10 | £12.75 to £61.25 |
| [Sanctuary Housing Association](https://jobsdato.com/companies/sanctuary-housing-association) | 97 | 75 | 77.3% | £13.45 | £12.71 to £23.15 |
| [Nando’s](https://jobsdato.com/companies/nandos) | 82 | 20 | 24.4% | £12.90 | £8.20 to £14.00 |
| [Nuffield Health](https://jobsdato.com/companies/nuffield-health) | 75 | 29 | 38.7% | £13.10 | £12.84 to £33.00 |
| [Priory Group](https://jobsdato.com/companies/priory-group) | 73 | 69 | 94.5% | £13.45 | £12.71 to £92.05 |
| [Pret A Manger](https://jobsdato.com/companies/pret-a-manger) | 50 | 40 | 80.0% | £14.10 | £12.75 to £15.10 |
| [Circle Health](https://jobsdato.com/companies/circle-health) | 49 | 25 | 51.0% | £16.60 | £12.30 to £50.00 |
| [Hilton Worldwide Holdings](https://jobsdato.com/companies/hilton-worldwide-holdings) | 40 | 22 | 55.0% | £13.26 | £12.71 to £15.73 |
| [G4S](https://jobsdato.com/companies/g4s) | 37 | 14 | 37.8% | £12.92 | £12.71 to £15.38 |
| [Busy Bees Nurseries](https://jobsdato.com/companies/busy-bees-nurseries) | 35 | 16 | 45.7% | £12.75 | £12.75 to £17.37 |
| [Biffa](https://jobsdato.com/companies/biffa) | 33 | 32 | 97.0% | £16.87 | £12.71 to £22.13 |
| [David Lloyd](https://jobsdato.com/companies/david-lloyd) | 33 | 28 | 84.8% | £14.00 | £13.00 to £20.00 |
| [Stagecoach](https://jobsdato.com/companies/stagecoach) | 32 | 30 | 93.8% | £15.50 | £12.21 to £25.73 |
| [Explore Learning](https://jobsdato.com/companies/explore-learning) | 30 | 0 | 0.0% | £8.40 | £8.00 to £8.40 |
| [Swissport International AG](https://jobsdato.com/companies/swissport-international-ag) | 27 | 18 | 66.7% | £13.53 | £12.91 to £15.60 |
| [ABM UK](https://jobsdato.com/companies/abm-uk) | 25 | 20 | 80.0% | £14.00 | £12.71 to £17.66 |
| [EMED Group](https://jobsdato.com/companies/emed-group) | 24 | 5 | 20.8% | £12.71 | £12.71 to £15.02 |
| [Arriva](https://jobsdato.com/companies/arriva) | 23 | 19 | 82.6% | £14.50 | £12.71 to £29.00 |
| [Marriott International](https://jobsdato.com/companies/marriott-international) | 23 | 15 | 65.2% | £13.62 | £12.71 to £17.24 |

## By Role Category

15 role categories with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| Role category | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| Driver | 545 | 484 | 88.8% | £13.68 | £5.00 to £21.40 |
| Retail and Hospitality | 490 | 153 | 31.2% | £13.00 | £8.00 to £17.30 |
| Care and Social Work | 151 | 100 | 66.2% | £13.30 | £12.71 to £39.50 |
| Cleaning and Housekeeping | 115 | 43 | 37.4% | £13.00 | £10.85 to £17.66 |
| Sales | 112 | 6 | 5.4% | £12.71 | £8.84 to £15.45 |
| Customer Support | 111 | 36 | 32.4% | £13.10 | £12.71 to £15.07 |
| Healthcare | 83 | 47 | 56.6% | £13.70 | £12.71 to £65.00 |
| Teaching and Education | 83 | 36 | 43.4% | £12.75 | £8.00 to £50.00 |
| Administrative | 56 | 21 | 37.5% | £13.10 | £8.00 to £37.50 |
| Technician and Trades | 52 | 50 | 96.2% | £17.75 | £9.68 to £24.00 |
| Internship | 46 | 14 | 30.4% | £12.46 | £8.00 to £16.00 |
| Warehouse | 37 | 19 | 51.4% | £13.21 | £12.71 to £15.55 |
| Nursing | 36 | 35 | 97.2% | £20.45 | £12.95 to £35.20 |
| Finance and Accounting | 13 | 12 | 92.3% | £22.50 | £12.02 to £22.50 |
| Manufacturing and Production | 6 | 4 | 66.7% | £13.85 | £12.21 to £16.20 |

## By UK City

Top 20 UK cities with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| City | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| [London](https://jobsdato.com/jobs/london) | 162 | 139 | 85.8% | £14.25 | £8.40 to £65.00 |
| [Glasgow](https://jobsdato.com/jobs/glasgow) | 45 | 26 | 57.8% | £13.45 | £8.00 to £22.00 |
| [Edinburgh](https://jobsdato.com/jobs/edinburgh) | 42 | 22 | 52.4% | £13.29 | £12.71 to £17.00 |
| [Manchester](https://jobsdato.com/jobs/manchester) | 40 | 25 | 62.5% | £13.68 | £8.00 to £23.00 |
| [Belfast](https://jobsdato.com/jobs/belfast) | 36 | 26 | 72.2% | £13.49 | £12.21 to £22.35 |
| [Birmingham](https://jobsdato.com/jobs/birmingham) | 36 | 21 | 58.3% | £13.27 | £12.71 to £25.00 |
| [Bristol](https://jobsdato.com/jobs/bristol) | 32 | 24 | 75.0% | £13.68 | £12.71 to £21.50 |
| [Leeds](https://jobsdato.com/jobs/leeds) | 27 | 18 | 66.7% | £13.68 | £8.40 to £37.00 |
| Oxford | 23 | 10 | 43.5% | £12.92 | £8.00 to £32.00 |
| [Cambridge](https://jobsdato.com/jobs/cambridge) | 22 | 13 | 59.1% | £13.28 | £12.71 to £39.00 |
| [Reading](https://jobsdato.com/jobs/reading) | 21 | 11 | 52.4% | £13.24 | £8.00 to £24.00 |
| Derby | 15 | 9 | 60.0% | £13.21 | £12.02 to £13.86 |
| Leicester | 15 | 9 | 60.0% | £13.68 | £8.00 to £20.90 |
| Inverness | 12 | 7 | 58.3% | £13.41 | £11.56 to £20.48 |
| Nottingham | 12 | 6 | 50.0% | £13.21 | £12.71 to £37.50 |
| Exeter | 11 | 8 | 72.7% | £14.87 | £12.71 to £25.00 |
| Milton Keynes | 11 | 7 | 63.6% | £13.68 | £8.40 to £19.00 |
| Newtownabbey | 11 | 4 | 36.4% | £13.10 | £13.10 to £13.68 |
| Southampton | 10 | 8 | 80.0% | £13.49 | £12.71 to £14.48 |
| Poole | 10 | 6 | 60.0% | £13.79 | £13.10 to £19.77 |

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
