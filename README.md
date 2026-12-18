# UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset

A daily-updated open dataset comparing advertised starting hourly wages in active UK GBP job ads against the **£13.21/hr** National Living Wage (age 21+) taking effect on **1 April 2027** (and **£11.27/hr** for ages 18 to 20). Published by [RoleFinder (jobsdato.com)](https://jobsdato.com/data/uk-hourly-pay-2027) under **CC BY 4.0**.

## Latest Snapshot

- **Snapshot date:** 18 December 2026 (`2026-12-18T13:12:34Z`)
- **Active UK hourly GBP ads counted:** 2,581 across 133 employers
- **Starting at £13.21/hr or more (April 2027 NLW):** **65.6%** (1,694 of 2,581 roles)
- **Top of pay range reaching £13.21/hr+:** 67.5% (1,741 roles)
- **Starting at £11.27/hr+ (April 2027 age 18 to 20 rate):** 97.8% (2,525 roles)
- **Starting hourly pay distribution:** median **£13.65/hr** (25th to 75th percentile: £13.10 to £14.35; min £8.00, max £65.00)
- **Retail and Hospitality gap:** only **33.2%** (166 of 500, median £12.96/hr) currently start at £13.21/hr or above (66.8% start below the April 2027 floor)
- **Sector contrast:** Healthcare is at **61.5%** (91 roles, median £13.70), while Care and Social Work sits at **76.3%** (169 roles) and Customer Support at **40.5%** (116 roles)
- **Major high-volume consumer employers:** Asda (32.1% of 159, median £13.10), B&Q (36.3% of 102, median £13.10), Nando’s (28.4% of 74, median £12.71), Bupa (50.0% of 84, median £13.22)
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
| [Royal Mail](https://jobsdato.com/companies/royal-mail) | 442 | 412 | 93.2% | £13.68 | £12.71 to £16.24 |
| [Sanctuary Housing Association](https://jobsdato.com/companies/sanctuary-housing-association) | 196 | 145 | 74.0% | £13.45 | £12.71 to £23.28 |
| [Tesco](https://jobsdato.com/companies/tesco) | 165 | 165 | 100.0% | £13.70 | £13.28 to £15.59 |
| [Asda](https://jobsdato.com/companies/asda) | 159 | 51 | 32.1% | £13.10 | £13.10 to £17.17 |
| [Co-op Group](https://jobsdato.com/companies/co-op-group) | 124 | 87 | 70.2% | £13.47 | £13.04 to £15.27 |
| [B&Q](https://jobsdato.com/companies/b-q) | 102 | 37 | 36.3% | £13.10 | £13.00 to £15.57 |
| [DCK Group](https://jobsdato.com/companies/dck-group) | 85 | 2 | 2.4% | £12.71 | £12.71 to £14.35 |
| [Bupa](https://jobsdato.com/companies/bupa) | 84 | 42 | 50.0% | £13.22 | £12.75 to £61.25 |
| [Nuffield Health](https://jobsdato.com/companies/nuffield-health) | 76 | 30 | 39.5% | £13.10 | £12.84 to £35.00 |
| [Nando’s](https://jobsdato.com/companies/nandos) | 74 | 21 | 28.4% | £12.71 | £8.20 to £13.99 |
| [Priory Group](https://jobsdato.com/companies/priory-group) | 66 | 63 | 95.5% | £13.45 | £12.71 to £65.00 |
| [Pret A Manger](https://jobsdato.com/companies/pret-a-manger) | 59 | 49 | 83.1% | £13.85 | £12.75 to £15.10 |
| [Circle Health](https://jobsdato.com/companies/circle-health) | 55 | 31 | 56.4% | £17.00 | £12.30 to £50.00 |
| [Hilton Worldwide Holdings](https://jobsdato.com/companies/hilton-worldwide-holdings) | 47 | 23 | 48.9% | £13.18 | £12.71 to £20.00 |
| [Swissport International AG](https://jobsdato.com/companies/swissport-international-ag) | 41 | 15 | 36.6% | £12.91 | £12.91 to £15.60 |
| [Busy Bees Nurseries](https://jobsdato.com/companies/busy-bees-nurseries) | 38 | 16 | 42.1% | £12.75 | £12.75 to £17.37 |
| [David Lloyd](https://jobsdato.com/companies/david-lloyd) | 36 | 30 | 83.3% | £13.85 | £13.00 to £29.00 |
| [G4S](https://jobsdato.com/companies/g4s) | 36 | 15 | 41.7% | £12.92 | £12.71 to £15.38 |
| [Stagecoach](https://jobsdato.com/companies/stagecoach) | 32 | 29 | 90.6% | £15.26 | £12.21 to £25.73 |
| [Marriott International](https://jobsdato.com/companies/marriott-international) | 27 | 18 | 66.7% | £13.52 | £12.71 to £15.01 |
| [Explore Learning](https://jobsdato.com/companies/explore-learning) | 26 | 0 | 0.0% | £8.40 | £8.40 to £8.40 |
| [Biffa](https://jobsdato.com/companies/biffa) | 25 | 24 | 96.0% | £16.87 | £12.71 to £22.13 |
| [Vodafone](https://jobsdato.com/companies/vodafone) | 23 | 23 | 100.0% | £13.72 | £13.45 to £14.80 |
| [EMED Group](https://jobsdato.com/companies/emed-group) | 22 | 10 | 45.5% | £12.84 | £12.71 to £15.02 |
| [Serco](https://jobsdato.com/companies/serco) | 22 | 9 | 40.9% | £12.73 | £8.00 to £19.57 |

## By Role Category

15 role categories with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| Role category | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| Driver | 573 | 521 | 90.9% | £13.68 | £12.21 to £19.46 |
| Retail and Hospitality | 500 | 166 | 33.2% | £12.96 | £8.00 to £20.00 |
| Care and Social Work | 169 | 129 | 76.3% | £13.45 | £12.71 to £39.50 |
| Cleaning and Housekeeping | 143 | 41 | 28.7% | £12.91 | £10.85 to £17.66 |
| Customer Support | 116 | 47 | 40.5% | £13.10 | £12.71 to £15.54 |
| Sales | 95 | 5 | 5.3% | £12.71 | £8.84 to £15.45 |
| Healthcare | 91 | 56 | 61.5% | £13.70 | £12.71 to £65.00 |
| Teaching and Education | 82 | 42 | 51.2% | £13.47 | £8.00 to £50.00 |
| Administrative | 57 | 27 | 47.4% | £13.10 | £8.00 to £37.50 |
| Technician and Trades | 50 | 47 | 94.0% | £17.50 | £9.68 to £24.00 |
| Internship | 46 | 14 | 30.4% | £12.46 | £8.00 to £16.00 |
| Nursing | 44 | 42 | 95.5% | £20.45 | £12.82 to £35.20 |
| Warehouse | 35 | 20 | 57.1% | £13.28 | £12.71 to £15.55 |
| Finance and Accounting | 14 | 13 | 92.9% | £22.50 | £12.02 to £27.00 |
| Manufacturing and Production | 8 | 4 | 50.0% | £13.25 | £12.21 to £16.20 |

## By UK City

Top 20 UK cities with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| City | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| [London](https://jobsdato.com/jobs/london) | 150 | 133 | 88.7% | £14.14 | £8.40 to £65.00 |
| [Edinburgh](https://jobsdato.com/jobs/edinburgh) | 50 | 23 | 46.0% | £13.10 | £12.71 to £17.00 |
| [Manchester](https://jobsdato.com/jobs/manchester) | 48 | 24 | 50.0% | £13.29 | £8.00 to £46.00 |
| [Birmingham](https://jobsdato.com/jobs/birmingham) | 45 | 25 | 55.6% | £13.27 | £12.71 to £36.50 |
| [Glasgow](https://jobsdato.com/jobs/glasgow) | 44 | 27 | 61.4% | £13.68 | £11.56 to £28.00 |
| [Belfast](https://jobsdato.com/jobs/belfast) | 35 | 27 | 77.1% | £13.55 | £12.21 to £22.35 |
| [Bristol](https://jobsdato.com/jobs/bristol) | 30 | 23 | 76.7% | £13.68 | £12.71 to £41.00 |
| Oxford | 26 | 11 | 42.3% | £12.94 | £12.71 to £32.00 |
| [Leeds](https://jobsdato.com/jobs/leeds) | 25 | 16 | 64.0% | £13.68 | £8.40 to £33.00 |
| [Cambridge](https://jobsdato.com/jobs/cambridge) | 20 | 13 | 65.0% | £13.69 | £12.71 to £39.00 |
| [Reading](https://jobsdato.com/jobs/reading) | 20 | 11 | 55.0% | £13.34 | £8.00 to £24.00 |
| Derby | 18 | 10 | 55.6% | £13.21 | £12.02 to £13.86 |
| Leicester | 16 | 10 | 62.5% | £13.56 | £8.00 to £20.90 |
| Southampton | 15 | 11 | 73.3% | £13.68 | £12.71 to £15.59 |
| Worcester | 13 | 9 | 69.2% | £13.27 | £12.71 to £15.34 |
| Chester | 12 | 8 | 66.7% | £13.45 | £12.71 to £22.50 |
| Poole | 12 | 8 | 66.7% | £13.95 | £13.10 to £19.77 |
| Inverness | 11 | 8 | 72.7% | £14.40 | £11.56 to £20.48 |
| Milton Keynes | 11 | 7 | 63.6% | £13.68 | £8.40 to £19.57 |
| Chelmsford | 11 | 5 | 45.5% | £13.20 | £12.71 to £19.80 |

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
Source: RoleFinder UK Hourly Pay vs. April 2027 National Living Wage dataset (https://jobsdato.com/data/uk-hourly-pay-2027), snapshot 2026-12-18, CC BY 4.0.
```

BibTeX:

```bibtex
@dataset{rolefinder_uk_hourly_pay_2027,
  author       = {{RoleFinder (jobsdato.com)}},
  title        = {{UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset}},
  year         = {2026},
  version      = {2026-12-18},
  publisher    = {RoleFinder},
  url          = {https://jobsdato.com/data/uk-hourly-pay-2027},
  license      = {CC-BY-4.0}
}
```
