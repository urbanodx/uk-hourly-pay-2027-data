# UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset

A daily-updated open dataset comparing advertised starting hourly wages in active UK GBP job ads against the **£13.21/hr** National Living Wage (age 21+) taking effect on **1 April 2027** (and **£11.27/hr** for ages 18 to 20). Published by [RoleFinder (jobsdato.com)](https://jobsdato.com/data/uk-hourly-pay-2027) under **CC BY 4.0**.

## Latest Snapshot

- **Snapshot date:** 19 December 2026 (`2026-12-19T10:40:09Z`)
- **Active UK hourly GBP ads counted:** 2,604 across 132 employers
- **Starting at £13.21/hr or more (April 2027 NLW):** **66.2%** (1,723 of 2,604 roles)
- **Top of pay range reaching £13.21/hr+:** 67.9% (1,768 roles)
- **Starting at £11.27/hr+ (April 2027 age 18 to 20 rate):** 97.9% (2,550 roles)
- **Starting hourly pay distribution:** median **£13.68/hr** (25th to 75th percentile: £13.10 to £14.35; min £8.00, max £65.00)
- **Retail and Hospitality gap:** only **33.8%** (174 of 515, median £12.91/hr) currently start at £13.21/hr or above (66.2% start below the April 2027 floor)
- **Sector contrast:** Healthcare is at **62.9%** (89 roles, median £13.70), while Care and Social Work sits at **77.6%** (170 roles) and Customer Support at **40.5%** (116 roles)
- **Major high-volume consumer employers:** Asda (31.9% of 144, median £13.10), B&Q (36.6% of 101, median £13.10), Nando’s (28.9% of 76, median £12.80), Bupa (51.8% of 83, median £13.25)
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
| [Royal Mail](https://jobsdato.com/companies/royal-mail) | 468 | 436 | 93.2% | £13.68 | £12.71 to £16.24 |
| [Sanctuary Housing Association](https://jobsdato.com/companies/sanctuary-housing-association) | 207 | 151 | 72.9% | £13.45 | £12.71 to £23.28 |
| [Tesco](https://jobsdato.com/companies/tesco) | 161 | 161 | 100.0% | £13.70 | £13.28 to £15.59 |
| [Asda](https://jobsdato.com/companies/asda) | 144 | 46 | 31.9% | £13.10 | £13.10 to £16.64 |
| [Co-op Group](https://jobsdato.com/companies/co-op-group) | 115 | 78 | 67.8% | £13.47 | £13.04 to £15.73 |
| [B&Q](https://jobsdato.com/companies/b-q) | 101 | 37 | 36.6% | £13.10 | £13.10 to £15.57 |
| [DCK Group](https://jobsdato.com/companies/dck-group) | 94 | 4 | 4.3% | £12.71 | £12.71 to £14.35 |
| [Bupa](https://jobsdato.com/companies/bupa) | 83 | 43 | 51.8% | £13.25 | £12.75 to £61.25 |
| [Nuffield Health](https://jobsdato.com/companies/nuffield-health) | 82 | 35 | 42.7% | £13.10 | £12.84 to £35.00 |
| [Nando’s](https://jobsdato.com/companies/nandos) | 76 | 22 | 28.9% | £12.80 | £8.20 to £14.29 |
| [Priory Group](https://jobsdato.com/companies/priory-group) | 68 | 65 | 95.6% | £13.45 | £12.71 to £65.00 |
| [Pret A Manger](https://jobsdato.com/companies/pret-a-manger) | 59 | 49 | 83.1% | £13.85 | £12.75 to £15.10 |
| [Circle Health](https://jobsdato.com/companies/circle-health) | 57 | 33 | 57.9% | £18.00 | £12.30 to £50.00 |
| [Hilton Worldwide Holdings](https://jobsdato.com/companies/hilton-worldwide-holdings) | 45 | 23 | 51.1% | £13.26 | £12.71 to £20.00 |
| [Swissport International AG](https://jobsdato.com/companies/swissport-international-ag) | 41 | 15 | 36.6% | £12.91 | £12.91 to £15.60 |
| [Busy Bees Nurseries](https://jobsdato.com/companies/busy-bees-nurseries) | 38 | 16 | 42.1% | £12.75 | £12.75 to £17.37 |
| [G4S](https://jobsdato.com/companies/g4s) | 37 | 17 | 45.9% | £12.92 | £12.71 to £15.38 |
| [Stagecoach](https://jobsdato.com/companies/stagecoach) | 34 | 31 | 91.2% | £15.25 | £12.21 to £25.73 |
| [David Lloyd](https://jobsdato.com/companies/david-lloyd) | 33 | 27 | 81.8% | £14.00 | £13.00 to £29.00 |
| [Marriott International](https://jobsdato.com/companies/marriott-international) | 26 | 17 | 65.4% | £13.52 | £12.71 to £17.42 |
| [Vodafone](https://jobsdato.com/companies/vodafone) | 25 | 25 | 100.0% | £13.72 | £13.45 to £15.85 |
| [Biffa](https://jobsdato.com/companies/biffa) | 25 | 24 | 96.0% | £16.87 | £12.71 to £22.13 |
| [Explore Learning](https://jobsdato.com/companies/explore-learning) | 25 | 0 | 0.0% | £8.40 | £8.40 to £8.40 |
| [Serco](https://jobsdato.com/companies/serco) | 24 | 11 | 45.8% | £12.97 | £8.00 to £19.57 |
| [EMED Group](https://jobsdato.com/companies/emed-group) | 22 | 10 | 45.5% | £12.84 | £12.71 to £15.02 |

## By Role Category

15 role categories with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| Role category | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| Driver | 598 | 546 | 91.3% | £13.68 | £12.21 to £19.46 |
| Retail and Hospitality | 515 | 174 | 33.8% | £12.91 | £8.00 to £20.00 |
| Care and Social Work | 170 | 132 | 77.6% | £13.45 | £12.71 to £39.50 |
| Cleaning and Housekeeping | 144 | 39 | 27.1% | £12.91 | £10.85 to £17.66 |
| Customer Support | 116 | 47 | 40.5% | £13.10 | £12.71 to £15.54 |
| Sales | 103 | 6 | 5.8% | £12.71 | £8.84 to £15.45 |
| Healthcare | 89 | 56 | 62.9% | £13.70 | £12.71 to £65.00 |
| Teaching and Education | 84 | 45 | 53.6% | £13.50 | £8.00 to £50.00 |
| Administrative | 56 | 26 | 46.4% | £13.10 | £8.00 to £37.50 |
| Nursing | 51 | 49 | 96.1% | £20.77 | £12.82 to £35.20 |
| Technician and Trades | 49 | 46 | 93.9% | £17.50 | £9.68 to £24.00 |
| Internship | 48 | 17 | 35.4% | £12.71 | £8.00 to £16.00 |
| Warehouse | 35 | 20 | 57.1% | £13.28 | £12.71 to £15.55 |
| Finance and Accounting | 11 | 10 | 90.9% | £14.51 | £12.02 to £27.00 |
| Manufacturing and Production | 8 | 4 | 50.0% | £13.25 | £12.21 to £16.20 |

## By UK City

Top 20 UK cities with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| City | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| [London](https://jobsdato.com/jobs/london) | 155 | 135 | 87.1% | £14.24 | £8.40 to £65.00 |
| [Manchester](https://jobsdato.com/jobs/manchester) | 49 | 26 | 53.1% | £13.50 | £8.00 to £46.00 |
| [Edinburgh](https://jobsdato.com/jobs/edinburgh) | 49 | 22 | 44.9% | £13.10 | £12.71 to £17.00 |
| [Birmingham](https://jobsdato.com/jobs/birmingham) | 46 | 26 | 56.5% | £13.27 | £12.71 to £36.50 |
| [Glasgow](https://jobsdato.com/jobs/glasgow) | 44 | 29 | 65.9% | £13.68 | £11.56 to £28.00 |
| [Belfast](https://jobsdato.com/jobs/belfast) | 35 | 27 | 77.1% | £13.55 | £12.21 to £22.35 |
| [Bristol](https://jobsdato.com/jobs/bristol) | 30 | 22 | 73.3% | £13.68 | £12.71 to £41.00 |
| Oxford | 27 | 12 | 44.4% | £12.96 | £12.71 to £32.00 |
| [Leeds](https://jobsdato.com/jobs/leeds) | 24 | 15 | 62.5% | £13.68 | £8.40 to £33.00 |
| [Cambridge](https://jobsdato.com/jobs/cambridge) | 20 | 14 | 70.0% | £13.71 | £12.71 to £39.00 |
| Derby | 18 | 10 | 55.6% | £13.21 | £12.02 to £13.86 |
| [Reading](https://jobsdato.com/jobs/reading) | 18 | 10 | 55.6% | £13.46 | £8.00 to £24.00 |
| Leicester | 16 | 10 | 62.5% | £13.56 | £8.00 to £20.90 |
| Southampton | 15 | 11 | 73.3% | £13.68 | £12.71 to £15.59 |
| Worcester | 13 | 9 | 69.2% | £13.27 | £12.71 to £15.34 |
| Poole | 11 | 8 | 72.7% | £14.00 | £13.10 to £19.77 |
| Chester | 11 | 7 | 63.6% | £13.45 | £12.71 to £16.59 |
| Chelmsford | 11 | 5 | 45.5% | £13.20 | £12.71 to £19.80 |
| Liverpool | 11 | 5 | 45.5% | £13.15 | £12.71 to £14.84 |
| Ipswich | 10 | 9 | 90.0% | £13.46 | £13.15 to £17.50 |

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
Source: RoleFinder UK Hourly Pay vs. April 2027 National Living Wage dataset (https://jobsdato.com/data/uk-hourly-pay-2027), snapshot 2026-12-19, CC BY 4.0.
```

BibTeX:

```bibtex
@dataset{rolefinder_uk_hourly_pay_2027,
  author       = {{RoleFinder (jobsdato.com)}},
  title        = {{UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset}},
  year         = {2026},
  version      = {2026-12-19},
  publisher    = {RoleFinder},
  url          = {https://jobsdato.com/data/uk-hourly-pay-2027},
  license      = {CC-BY-4.0}
}
```
