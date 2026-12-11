# UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset

A daily-updated open dataset comparing advertised starting hourly wages in active UK GBP job ads against the **£13.21/hr** National Living Wage (age 21+) taking effect on **1 April 2027** (and **£11.27/hr** for ages 18 to 20). Published by [RoleFinder (jobsdato.com)](https://jobsdato.com/data/uk-hourly-pay-2027) under **CC BY 4.0**.

## Latest Snapshot

- **Snapshot date:** 10 December 2026 (`2026-12-10T23:54:17Z`)
- **Active UK hourly GBP ads counted:** 2,353 across 122 employers
- **Starting at £13.21/hr or more (April 2027 NLW):** **60.3%** (1,420 of 2,353 roles)
- **Top of pay range reaching £13.21/hr+:** 62.6% (1,472 roles)
- **Starting at £11.27/hr+ (April 2027 age 18 to 20 rate):** 96.8% (2,278 roles)
- **Starting hourly pay distribution:** median **£13.50/hr** (25th to 75th percentile: £13.00 to £14.25; min £5.00, max £92.05)
- **Retail and Hospitality gap:** only **29.3%** (142 of 485, median £13.00/hr) currently start at £13.21/hr or above (70.7% start below the April 2027 floor)
- **Sector contrast:** Healthcare is at **55.6%** (72 roles, median £13.70), while Care and Social Work sits at **62.9%** (132 roles) and Customer Support at **34.4%** (125 roles)
- **Major high-volume consumer employers:** Asda (32.2% of 177, median £13.10), B&Q (41.5% of 123, median £13.10), Nando’s (17.5% of 80, median £12.96), BUPA (49.3% of 75, median £13.20), Moto Hospitality (16.7% of 30, median £12.95)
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
| [Royal Mail](https://jobsdato.com/companies/royal-mail) | 337 | 319 | 94.7% | £13.68 | £12.71 to £16.24 |
| [Asda](https://jobsdato.com/companies/asda) | 177 | 57 | 32.2% | £13.10 | £13.00 to £17.17 |
| [Co-op Group](https://jobsdato.com/companies/co-op-group) | 125 | 72 | 57.6% | £13.24 | £13.04 to £17.02 |
| [B&Q](https://jobsdato.com/companies/b-q) | 123 | 51 | 41.5% | £13.10 | £13.00 to £15.57 |
| [Tesco](https://jobsdato.com/companies/tesco) | 117 | 117 | 100.0% | £13.70 | £13.28 to £15.59 |
| [DCK Group](https://jobsdato.com/companies/dck-group) | 114 | 14 | 12.3% | £12.71 | £12.71 to £14.71 |
| [Nando’s](https://jobsdato.com/companies/nandos) | 80 | 14 | 17.5% | £12.96 | £12.71 to £14.00 |
| [BUPA](https://jobsdato.com/companies/bupa) | 75 | 37 | 49.3% | £13.20 | £12.00 to £61.25 |
| [Priory Group](https://jobsdato.com/companies/priory-group) | 70 | 65 | 92.9% | £13.45 | £12.71 to £92.05 |
| [Sanctuary Housing Association](https://jobsdato.com/companies/sanctuary-housing-association) | 61 | 51 | 83.6% | £13.76 | £12.71 to £21.69 |
| [G4S](https://jobsdato.com/companies/g4s) | 54 | 24 | 44.4% | £12.92 | £12.71 to £16.52 |
| [Pret A Manger](https://jobsdato.com/companies/pret-a-manger) | 51 | 36 | 70.6% | £14.10 | £12.75 to £15.25 |
| [Nuffield Health](https://jobsdato.com/companies/nuffield-health) | 48 | 9 | 18.8% | £13.00 | £12.84 to £30.00 |
| [Circle Health](https://jobsdato.com/companies/circle-health) | 41 | 21 | 51.2% | £17.00 | £12.30 to £35.00 |
| [Busy Bees Nurseries](https://jobsdato.com/companies/busy-bees-nurseries) | 37 | 14 | 37.8% | £12.75 | £12.75 to £17.37 |
| [Biffa](https://jobsdato.com/companies/biffa) | 36 | 36 | 100.0% | £16.87 | £14.00 to £22.13 |
| [Hilton Worldwide Holdings](https://jobsdato.com/companies/hilton-worldwide-holdings) | 33 | 17 | 51.5% | £13.26 | £12.71 to £15.00 |
| [David Lloyd](https://jobsdato.com/companies/david-lloyd) | 31 | 22 | 71.0% | £13.70 | £13.00 to £28.00 |
| [Swissport International AG](https://jobsdato.com/companies/swissport-international-ag) | 31 | 18 | 58.1% | £13.49 | £12.91 to £15.60 |
| [Travelex](https://jobsdato.com/companies/travelex) | 30 | 30 | 100.0% | £13.50 | £13.50 to £14.00 |
| [Stagecoach](https://jobsdato.com/companies/stagecoach) | 30 | 28 | 93.3% | £15.00 | £12.21 to £25.73 |
| [Moto Hospitality](https://jobsdato.com/companies/moto-hospitality) | 30 | 5 | 16.7% | £12.95 | £12.90 to £14.90 |
| [Explore Learning](https://jobsdato.com/companies/explore-learning) | 27 | 0 | 0.0% | £8.40 | £8.00 to £8.40 |
| [EMED Group](https://jobsdato.com/companies/emed-group) | 24 | 6 | 25.0% | £13.00 | £12.71 to £15.02 |
| [Specsavers](https://jobsdato.com/companies/specsavers) | 24 | 0 | 0.0% | £12.91 | £8.00 to £12.91 |

## By Role Category

16 role categories with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| Role category | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| Driver | 492 | 426 | 86.6% | £13.68 | £5.00 to £21.40 |
| Retail and Hospitality | 485 | 142 | 29.3% | £13.00 | £8.00 to £17.30 |
| Care and Social Work | 132 | 83 | 62.9% | £13.30 | £8.00 to £39.50 |
| Customer Support | 125 | 43 | 34.4% | £13.10 | £10.00 to £15.10 |
| Sales | 122 | 10 | 8.2% | £12.71 | £8.84 to £14.80 |
| Cleaning and Housekeeping | 112 | 40 | 35.7% | £12.92 | £10.85 to £17.66 |
| Teaching and Education | 74 | 30 | 40.5% | £9.00 | £8.00 to £56.96 |
| Healthcare | 72 | 40 | 55.6% | £13.70 | £8.00 to £70.00 |
| Internship | 64 | 14 | 21.9% | £9.84 | £8.00 to £16.14 |
| Technician and Trades | 46 | 44 | 95.7% | £18.76 | £9.68 to £27.00 |
| Administrative | 38 | 18 | 47.4% | £13.10 | £9.00 to £37.50 |
| Warehouse | 36 | 18 | 50.0% | £13.21 | £12.71 to £16.00 |
| Nursing | 32 | 31 | 96.9% | £20.00 | £12.95 to £35.20 |
| Finance and Accounting | 11 | 10 | 90.9% | £22.50 | £13.00 to £22.50 |
| Manufacturing and Production | 6 | 4 | 66.7% | £13.85 | £12.21 to £16.20 |
| Research and Science | 5 | 3 | 60.0% | £17.00 | £9.68 to £23.00 |

## By UK City

Top 20 UK cities with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| City | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| [London](https://jobsdato.com/jobs/london) | 181 | 153 | 84.5% | £14.64 | £8.40 to £65.00 |
| [Manchester](https://jobsdato.com/jobs/manchester) | 46 | 30 | 65.2% | £13.68 | £8.00 to £19.06 |
| [Edinburgh](https://jobsdato.com/jobs/edinburgh) | 46 | 21 | 45.7% | £13.04 | £12.71 to £17.00 |
| [Bristol](https://jobsdato.com/jobs/bristol) | 39 | 27 | 69.2% | £13.53 | £12.71 to £21.50 |
| [Glasgow](https://jobsdato.com/jobs/glasgow) | 39 | 19 | 48.7% | £13.10 | £8.00 to £22.00 |
| [Birmingham](https://jobsdato.com/jobs/birmingham) | 33 | 22 | 66.7% | £13.45 | £12.71 to £17.00 |
| [Belfast](https://jobsdato.com/jobs/belfast) | 33 | 21 | 63.6% | £13.45 | £11.56 to £70.00 |
| [Leeds](https://jobsdato.com/jobs/leeds) | 22 | 15 | 68.2% | £13.68 | £8.40 to £37.00 |
| [Cambridge](https://jobsdato.com/jobs/cambridge) | 22 | 14 | 63.6% | £13.28 | £12.81 to £39.00 |
| Oxford | 22 | 6 | 27.3% | £12.92 | £8.00 to £25.73 |
| [Reading](https://jobsdato.com/jobs/reading) | 19 | 10 | 52.6% | £13.24 | £8.00 to £24.00 |
| Brighton | 15 | 11 | 73.3% | £14.57 | £8.20 to £35.00 |
| Leicester | 15 | 8 | 53.3% | £13.68 | £8.00 to £20.59 |
| Nottingham | 13 | 7 | 53.8% | £13.24 | £8.00 to £37.50 |
| Milton Keynes | 12 | 7 | 58.3% | £13.73 | £8.40 to £19.00 |
| Southampton | 11 | 10 | 90.9% | £13.68 | £12.71 to £22.00 |
| Peterborough | 10 | 7 | 70.0% | £13.68 | £12.71 to £21.00 |
| Poole | 10 | 6 | 60.0% | £13.79 | £13.10 to £20.00 |
| Newtownabbey | 10 | 3 | 30.0% | £13.10 | £12.71 to £13.68 |
| Exeter | 9 | 7 | 77.8% | £14.87 | £12.71 to £24.10 |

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
Source: RoleFinder UK Hourly Pay vs. April 2027 National Living Wage dataset (https://jobsdato.com/data/uk-hourly-pay-2027), snapshot 2026-12-10, CC BY 4.0.
```

BibTeX:

```bibtex
@dataset{rolefinder_uk_hourly_pay_2027,
  author       = {{RoleFinder (jobsdato.com)}},
  title        = {{UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset}},
  year         = {2026},
  version      = {2026-12-10},
  publisher    = {RoleFinder},
  url          = {https://jobsdato.com/data/uk-hourly-pay-2027},
  license      = {CC-BY-4.0}
}
```
