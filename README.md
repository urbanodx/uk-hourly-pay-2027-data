# UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset

A daily-updated open dataset comparing advertised starting hourly wages in active UK GBP job ads against the **£13.21/hr** National Living Wage (age 21+) taking effect on **1 April 2027** (and **£11.27/hr** for ages 18 to 20). Published by [RoleFinder (jobsdato.com)](https://jobsdato.com/data/uk-hourly-pay-2027) under **CC BY 4.0**.

## Latest Snapshot

- **Snapshot date:** 25 December 2026 (`2026-12-25T11:47:50Z`)
- **Active UK hourly GBP ads counted:** 2,418 across 135 employers
- **Starting at £13.21/hr or more (April 2027 NLW):** **67.2%** (1,625 of 2,418 roles)
- **Top of pay range reaching £13.21/hr+:** 69.1% (1,671 roles)
- **Starting at £11.27/hr+ (April 2027 age 18 to 20 rate):** 98.2% (2,374 roles)
- **Starting hourly pay distribution:** median **£13.68/hr** (25th to 75th percentile: £13.10 to £14.48; min £8.00, max £65.00)
- **Retail and Hospitality gap:** only **31.5%** (148 of 470, median £12.90/hr) currently start at £13.21/hr or above (68.5% start below the April 2027 floor)
- **Sector contrast:** Healthcare is at **64.4%** (90 roles, median £14.69), while Care and Social Work sits at **79.9%** (154 roles) and Customer Support at **36.4%** (99 roles)
- **Major high-volume consumer employers:** Asda (36.4% of 121, median £13.10), B&Q (38.2% of 89, median £13.10), Nando’s (28.8% of 73, median £12.90), Bupa (44.2% of 77, median £13.10), Moto Hospitality (26.1% of 23, median £12.90)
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
| [Royal Mail](https://jobsdato.com/companies/royal-mail) | 442 | 411 | 93.0% | £13.68 | £12.71 to £16.24 |
| [Sanctuary Housing Association](https://jobsdato.com/companies/sanctuary-housing-association) | 266 | 193 | 72.6% | £13.45 | £12.71 to £23.28 |
| [Tesco](https://jobsdato.com/companies/tesco) | 147 | 147 | 100.0% | £13.70 | £13.28 to £15.59 |
| [Asda](https://jobsdato.com/companies/asda) | 121 | 44 | 36.4% | £13.10 | £13.10 to £16.64 |
| [Co-op Group](https://jobsdato.com/companies/co-op-group) | 106 | 72 | 67.9% | £13.47 | £13.04 to £17.39 |
| [B&Q](https://jobsdato.com/companies/b-q) | 89 | 34 | 38.2% | £13.10 | £13.10 to £15.57 |
| [DCK Group](https://jobsdato.com/companies/dck-group) | 83 | 3 | 3.6% | £12.71 | £12.71 to £13.71 |
| [Nuffield Health](https://jobsdato.com/companies/nuffield-health) | 77 | 37 | 48.1% | £13.10 | £12.84 to £35.00 |
| [Bupa](https://jobsdato.com/companies/bupa) | 77 | 34 | 44.2% | £13.10 | £12.75 to £61.25 |
| [Nando’s](https://jobsdato.com/companies/nandos) | 73 | 21 | 28.8% | £12.90 | £8.20 to £14.29 |
| [Circle Health](https://jobsdato.com/companies/circle-health) | 56 | 40 | 71.4% | £20.00 | £12.30 to £50.00 |
| [Serco](https://jobsdato.com/companies/serco) | 48 | 35 | 72.9% | £13.56 | £8.00 to £19.57 |
| [Priory Group](https://jobsdato.com/companies/priory-group) | 43 | 42 | 97.7% | £13.45 | £12.71 to £65.00 |
| [Swissport International AG](https://jobsdato.com/companies/swissport-international-ag) | 39 | 13 | 33.3% | £12.91 | £12.91 to £15.60 |
| [Stagecoach](https://jobsdato.com/companies/stagecoach) | 34 | 32 | 94.1% | £15.63 | £13.13 to £23.39 |
| [Hilton Worldwide Holdings](https://jobsdato.com/companies/hilton-worldwide-holdings) | 33 | 15 | 45.5% | £13.09 | £12.71 to £20.00 |
| [Marriott International](https://jobsdato.com/companies/marriott-international) | 31 | 22 | 71.0% | £13.61 | £12.71 to £18.13 |
| [Busy Bees Nurseries](https://jobsdato.com/companies/busy-bees-nurseries) | 30 | 11 | 36.7% | £12.75 | £12.75 to £17.37 |
| [G4S](https://jobsdato.com/companies/g4s) | 29 | 15 | 51.7% | £13.41 | £12.71 to £15.38 |
| [Bright Horizons](https://jobsdato.com/companies/bright-horizons) | 28 | 26 | 92.9% | £14.24 | £12.75 to £14.98 |
| [SSP Deutschland](https://jobsdato.com/companies/ssp-deutschland) | 26 | 11 | 42.3% | £12.85 | £12.71 to £15.70 |
| [Biffa](https://jobsdato.com/companies/biffa) | 25 | 24 | 96.0% | £16.87 | £12.71 to £22.13 |
| [David Lloyd](https://jobsdato.com/companies/david-lloyd) | 23 | 20 | 87.0% | £14.00 | £13.00 to £45.00 |
| [Moto Hospitality](https://jobsdato.com/companies/moto-hospitality) | 23 | 6 | 26.1% | £12.90 | £10.82 to £14.90 |
| [Vodafone](https://jobsdato.com/companies/vodafone) | 21 | 21 | 100.0% | £13.45 | £13.45 to £15.85 |

## By Role Category

18 role categories with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| Role category | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| Driver | 549 | 514 | 93.6% | £13.68 | £12.71 to £19.46 |
| Retail and Hospitality | 470 | 148 | 31.5% | £12.90 | £8.00 to £26.00 |
| Care and Social Work | 154 | 123 | 79.9% | £13.45 | £8.00 to £48.00 |
| Cleaning and Housekeeping | 133 | 35 | 26.3% | £12.91 | £10.85 to £17.00 |
| Customer Support | 99 | 36 | 36.4% | £13.10 | £12.71 to £26.00 |
| Sales | 97 | 7 | 7.2% | £12.71 | £8.84 to £14.80 |
| Healthcare | 90 | 58 | 64.4% | £14.69 | £12.71 to £65.00 |
| Teaching and Education | 71 | 49 | 69.0% | £14.36 | £8.00 to £50.00 |
| Nursing | 48 | 47 | 97.9% | £21.15 | £12.82 to £35.20 |
| Administrative | 47 | 24 | 51.1% | £13.21 | £8.00 to £17.62 |
| Technician and Trades | 46 | 43 | 93.5% | £17.32 | £8.00 to £24.00 |
| Internship | 39 | 17 | 43.6% | £12.91 | £8.00 to £27.50 |
| Warehouse | 29 | 16 | 55.2% | £13.25 | £12.71 to £17.00 |
| Chef and Cook | 23 | 20 | 87.0% | £13.58 | £12.71 to £26.00 |
| Finance and Accounting | 12 | 10 | 83.3% | £18.77 | £12.02 to £22.50 |
| Security Guard | 9 | 5 | 55.6% | £13.45 | £12.71 to £16.62 |
| Manufacturing and Production | 9 | 4 | 44.4% | £13.10 | £12.71 to £17.64 |
| Accountant | 6 | 6 | 100.0% | £22.50 | £22.50 to £22.50 |

## By UK City

Top 20 UK cities with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| City | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| [London](https://jobsdato.com/jobs/london) | 158 | 130 | 82.3% | £14.24 | £8.40 to £61.25 |
| [Manchester](https://jobsdato.com/jobs/manchester) | 49 | 25 | 51.0% | £13.25 | £8.00 to £46.00 |
| [Birmingham](https://jobsdato.com/jobs/birmingham) | 48 | 28 | 58.3% | £13.27 | £8.20 to £36.50 |
| [Edinburgh](https://jobsdato.com/jobs/edinburgh) | 45 | 23 | 51.1% | £13.45 | £12.71 to £17.00 |
| [Glasgow](https://jobsdato.com/jobs/glasgow) | 36 | 22 | 61.1% | £13.68 | £11.56 to £28.00 |
| [Belfast](https://jobsdato.com/jobs/belfast) | 31 | 25 | 80.6% | £13.57 | £12.71 to £22.35 |
| [Bristol](https://jobsdato.com/jobs/bristol) | 24 | 22 | 91.7% | £13.68 | £12.71 to £41.00 |
| [Leeds](https://jobsdato.com/jobs/leeds) | 24 | 14 | 58.3% | £13.36 | £8.40 to £33.00 |
| Oxford | 22 | 10 | 45.5% | £13.10 | £12.71 to £32.00 |
| Southampton | 20 | 14 | 70.0% | £13.45 | £12.71 to £15.59 |
| Exeter | 15 | 12 | 80.0% | £13.70 | £12.71 to £40.00 |
| Leicester | 15 | 8 | 53.3% | £13.29 | £8.00 to £20.90 |
| [Reading](https://jobsdato.com/jobs/reading) | 14 | 8 | 57.1% | £13.36 | £8.00 to £24.00 |
| Derby | 14 | 6 | 42.9% | £12.96 | £12.02 to £13.86 |
| Brighton | 13 | 12 | 92.3% | £14.50 | £12.71 to £50.00 |
| Ipswich | 13 | 12 | 92.3% | £13.68 | £13.15 to £17.50 |
| Liverpool | 12 | 7 | 58.3% | £13.27 | £12.71 to £14.18 |
| Chester | 12 | 5 | 41.7% | £12.87 | £12.71 to £21.75 |
| [Cambridge](https://jobsdato.com/jobs/cambridge) | 11 | 9 | 81.8% | £13.68 | £12.90 to £39.00 |
| Chelmsford | 11 | 5 | 45.5% | £13.20 | £12.71 to £19.80 |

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
Source: RoleFinder UK Hourly Pay vs. April 2027 National Living Wage dataset (https://jobsdato.com/data/uk-hourly-pay-2027), snapshot 2026-12-25, CC BY 4.0.
```

BibTeX:

```bibtex
@dataset{rolefinder_uk_hourly_pay_2027,
  author       = {{RoleFinder (jobsdato.com)}},
  title        = {{UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset}},
  year         = {2026},
  version      = {2026-12-25},
  publisher    = {RoleFinder},
  url          = {https://jobsdato.com/data/uk-hourly-pay-2027},
  license      = {CC-BY-4.0}
}
```
