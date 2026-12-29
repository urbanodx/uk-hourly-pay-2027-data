# UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset

A daily-updated open dataset comparing advertised starting hourly wages in active UK GBP job ads against the **£13.21/hr** National Living Wage (age 21+) taking effect on **1 April 2027** (and **£11.27/hr** for ages 18 to 20). Published by [RoleFinder (jobsdato.com)](https://jobsdato.com/data/uk-hourly-pay-2027) under **CC BY 4.0**.

## Latest Snapshot

- **Snapshot date:** 29 December 2026 (`2026-12-29T14:13:16Z`)
- **Active UK hourly GBP ads counted:** 2,100 across 135 employers
- **Starting at £13.21/hr or more (April 2027 NLW):** **67.4%** (1,415 of 2,100 roles)
- **Top of pay range reaching £13.21/hr+:** 69.2% (1,453 roles)
- **Starting at £11.27/hr+ (April 2027 age 18 to 20 rate):** 98.5% (2,068 roles)
- **Starting hourly pay distribution:** median **£13.68/hr** (25th to 75th percentile: £13.10 to £14.48; min £8.00, max £65.00)
- **Retail and Hospitality gap:** only **33.0%** (127 of 385, median £12.90/hr) currently start at £13.21/hr or above (67.0% start below the April 2027 floor)
- **Sector contrast:** Healthcare is at **68.2%** (85 roles, median £15.68), while Care and Social Work sits at **64.2%** (120 roles) and Customer Support at **40.0%** (95 roles)
- **Major high-volume consumer employers:** Asda (37.0% of 100, median £13.10), B&Q (33.3% of 72, median £13.10), Nando’s (27.9% of 68, median £12.80), Bupa (39.7% of 73, median £13.10), Moto Hospitality (29.2% of 24, median £12.90)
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
| [Royal Mail](https://jobsdato.com/companies/royal-mail) | 385 | 363 | 94.3% | £13.68 | £12.71 to £16.24 |
| [Tesco](https://jobsdato.com/companies/tesco) | 155 | 155 | 100.0% | £14.18 | £13.28 to £15.59 |
| [Asda](https://jobsdato.com/companies/asda) | 100 | 37 | 37.0% | £13.10 | £13.10 to £15.64 |
| [Sanctuary Housing Association](https://jobsdato.com/companies/sanctuary-housing-association) | 87 | 64 | 73.6% | £13.45 | £12.71 to £21.97 |
| [Co-op Group](https://jobsdato.com/companies/co-op-group) | 85 | 61 | 71.8% | £13.47 | £13.04 to £17.39 |
| [DCK Group](https://jobsdato.com/companies/dck-group) | 80 | 2 | 2.5% | £12.71 | £12.71 to £13.71 |
| [Bupa](https://jobsdato.com/companies/bupa) | 73 | 29 | 39.7% | £13.10 | £12.75 to £34.00 |
| [B&Q](https://jobsdato.com/companies/b-q) | 72 | 24 | 33.3% | £13.10 | £13.10 to £14.91 |
| [Nuffield Health](https://jobsdato.com/companies/nuffield-health) | 71 | 34 | 47.9% | £13.10 | £12.84 to £35.00 |
| [Nando’s](https://jobsdato.com/companies/nandos) | 68 | 19 | 27.9% | £12.80 | £8.20 to £14.29 |
| [Circle Health](https://jobsdato.com/companies/circle-health) | 61 | 43 | 70.5% | £20.00 | £12.71 to £50.00 |
| [Bright Horizons](https://jobsdato.com/companies/bright-horizons) | 54 | 52 | 96.3% | £14.24 | £12.94 to £15.00 |
| [Serco](https://jobsdato.com/companies/serco) | 44 | 34 | 77.3% | £13.56 | £8.00 to £19.57 |
| [EMED Group](https://jobsdato.com/companies/emed-group) | 43 | 18 | 41.9% | £12.71 | £12.71 to £14.80 |
| [Swissport International AG](https://jobsdato.com/companies/swissport-international-ag) | 37 | 11 | 29.7% | £12.91 | £12.91 to £13.79 |
| [Priory Group](https://jobsdato.com/companies/priory-group) | 31 | 31 | 100.0% | £13.45 | £13.45 to £65.00 |
| [Hilton Worldwide Holdings](https://jobsdato.com/companies/hilton-worldwide-holdings) | 31 | 14 | 45.2% | £13.09 | £12.71 to £20.00 |
| [Stagecoach](https://jobsdato.com/companies/stagecoach) | 30 | 28 | 93.3% | £15.27 | £13.13 to £20.48 |
| [Marriott International](https://jobsdato.com/companies/marriott-international) | 26 | 20 | 76.9% | £13.73 | £12.71 to £18.13 |
| [SSP Deutschland](https://jobsdato.com/companies/ssp-deutschland) | 25 | 12 | 48.0% | £12.85 | £12.71 to £15.70 |
| [Busy Bees Nurseries](https://jobsdato.com/companies/busy-bees-nurseries) | 24 | 8 | 33.3% | £12.75 | £12.75 to £17.37 |
| [Moto Hospitality](https://jobsdato.com/companies/moto-hospitality) | 24 | 7 | 29.2% | £12.90 | £10.82 to £14.90 |
| [David Lloyd](https://jobsdato.com/companies/david-lloyd) | 23 | 19 | 82.6% | £13.70 | £13.00 to £45.00 |
| [Biffa](https://jobsdato.com/companies/biffa) | 22 | 21 | 95.5% | £16.87 | £12.71 to £22.13 |
| [G4S](https://jobsdato.com/companies/g4s) | 19 | 15 | 78.9% | £13.45 | £12.71 to £16.00 |

## By Role Category

18 role categories with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| Role category | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| Driver | 494 | 465 | 94.1% | £13.68 | £12.71 to £19.46 |
| Retail and Hospitality | 385 | 127 | 33.0% | £12.90 | £8.20 to £37.00 |
| Care and Social Work | 120 | 77 | 64.2% | £13.45 | £8.00 to £48.00 |
| Sales | 103 | 10 | 9.7% | £12.71 | £8.84 to £14.80 |
| Customer Support | 95 | 38 | 40.0% | £13.10 | £12.71 to £26.00 |
| Cleaning and Housekeeping | 89 | 27 | 30.3% | £12.91 | £10.85 to £37.00 |
| Teaching and Education | 85 | 71 | 83.5% | £14.36 | £8.00 to £50.00 |
| Healthcare | 85 | 58 | 68.2% | £15.68 | £12.71 to £65.00 |
| Administrative | 49 | 25 | 51.0% | £13.21 | £8.00 to £15.42 |
| Technician and Trades | 39 | 36 | 92.3% | £17.00 | £8.00 to £24.00 |
| Internship | 34 | 17 | 50.0% | £13.21 | £8.00 to £27.50 |
| Nursing | 33 | 32 | 97.0% | £20.00 | £12.82 to £35.20 |
| Warehouse | 29 | 18 | 62.1% | £13.34 | £12.71 to £27.00 |
| Chef and Cook | 25 | 22 | 88.0% | £13.58 | £12.71 to £26.00 |
| Finance and Accounting | 10 | 9 | 90.0% | £14.77 | £13.09 to £22.50 |
| Manufacturing and Production | 9 | 4 | 44.4% | £13.10 | £12.71 to £17.64 |
| Physical Therapist | 7 | 7 | 100.0% | £23.00 | £20.00 to £25.10 |
| Security Guard | 6 | 4 | 66.7% | £13.45 | £12.71 to £14.26 |

## By UK City

Top 20 UK cities with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| City | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| [London](https://jobsdato.com/jobs/london) | 143 | 122 | 85.3% | £14.34 | £12.71 to £39.04 |
| [Manchester](https://jobsdato.com/jobs/manchester) | 44 | 23 | 52.3% | £13.25 | £12.71 to £46.00 |
| [Birmingham](https://jobsdato.com/jobs/birmingham) | 38 | 17 | 44.7% | £12.91 | £8.20 to £36.50 |
| [Edinburgh](https://jobsdato.com/jobs/edinburgh) | 37 | 17 | 45.9% | £13.10 | £12.71 to £37.00 |
| [Glasgow](https://jobsdato.com/jobs/glasgow) | 31 | 16 | 51.6% | £13.68 | £11.56 to £28.00 |
| [Belfast](https://jobsdato.com/jobs/belfast) | 29 | 21 | 72.4% | £13.49 | £11.56 to £22.35 |
| [Bristol](https://jobsdato.com/jobs/bristol) | 22 | 20 | 90.9% | £13.64 | £12.71 to £41.00 |
| [Leeds](https://jobsdato.com/jobs/leeds) | 19 | 10 | 52.6% | £13.25 | £12.71 to £33.00 |
| Southampton | 17 | 12 | 70.6% | £13.45 | £12.71 to £15.59 |
| [Reading](https://jobsdato.com/jobs/reading) | 16 | 10 | 62.5% | £13.62 | £8.00 to £25.00 |
| Brighton | 14 | 12 | 85.7% | £14.09 | £12.71 to £50.00 |
| Guildford | 14 | 9 | 64.3% | £13.52 | £12.71 to £25.00 |
| Oxford | 14 | 8 | 57.1% | £13.84 | £12.71 to £32.00 |
| Leicester | 12 | 8 | 66.7% | £13.48 | £8.00 to £20.90 |
| Derby | 11 | 5 | 45.5% | £13.02 | £12.71 to £13.86 |
| Luton | 11 | 0 | 0.0% | £12.91 | £8.40 to £13.04 |
| Aberdeen | 10 | 9 | 90.0% | £13.60 | £13.09 to £16.87 |
| Exeter | 10 | 8 | 80.0% | £13.77 | £12.71 to £25.00 |
| Liverpool | 10 | 7 | 70.0% | £13.62 | £12.71 to £14.18 |
| [Cardiff](https://jobsdato.com/jobs/cardiff) | 10 | 6 | 60.0% | £13.50 | £12.71 to £15.84 |

## Methodology & Caveats

- Counts open UK job ads on JobsDato stating an explicit hourly wage in GBP with starting pay between £4.00 and £200.00 per hour.
- Compares starting hourly pay (min) against £13.21/hr, the UK National Living Wage for workers aged 21 and over from 1 April 2027 (£11.27/hr for ages 18 to 20). Source: https://www.gov.uk/national-minimum-wage-rates (checked 22 December 2026).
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
Source: RoleFinder UK Hourly Pay vs. April 2027 National Living Wage dataset (https://jobsdato.com/data/uk-hourly-pay-2027), snapshot 2026-12-29, CC BY 4.0.
```

BibTeX:

```bibtex
@dataset{rolefinder_uk_hourly_pay_2027,
  author       = {{RoleFinder (jobsdato.com)}},
  title        = {{UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset}},
  year         = {2026},
  version      = {2026-12-29},
  publisher    = {RoleFinder},
  url          = {https://jobsdato.com/data/uk-hourly-pay-2027},
  license      = {CC-BY-4.0}
}
```
