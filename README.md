# UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset

A daily-updated open dataset comparing advertised starting hourly wages in active UK GBP job ads against the **£13.21/hr** National Living Wage (age 21+) taking effect on **1 April 2027** (and **£11.27/hr** for ages 18 to 20). Published by [RoleFinder (jobsdato.com)](https://jobsdato.com/data/uk-hourly-pay-2027) under **CC BY 4.0**.

## Latest Snapshot

- **Snapshot date:** 20 December 2026 (`2026-12-20T11:25:01Z`)
- **Active UK hourly GBP ads counted:** 2,554 across 132 employers
- **Starting at £13.21/hr or more (April 2027 NLW):** **65.8%** (1,681 of 2,554 roles)
- **Top of pay range reaching £13.21/hr+:** 67.5% (1,725 roles)
- **Starting at £11.27/hr+ (April 2027 age 18 to 20 rate):** 97.9% (2,501 roles)
- **Starting hourly pay distribution:** median **£13.68/hr** (25th to 75th percentile: £13.10 to £14.39; min £8.00, max £65.00)
- **Retail and Hospitality gap:** only **32.6%** (162 of 497, median £12.90/hr) currently start at £13.21/hr or above (67.4% start below the April 2027 floor)
- **Sector contrast:** Healthcare is at **62.5%** (88 roles, median £13.71), while Care and Social Work sits at **77.8%** (171 roles) and Customer Support at **40.0%** (115 roles)
- **Major high-volume consumer employers:** Asda (32.0% of 147, median £13.10), B&Q (36.6% of 101, median £13.10), Nando’s (27.4% of 73, median £12.71), Bupa (52.4% of 84, median £13.25)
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
| [Royal Mail](https://jobsdato.com/companies/royal-mail) | 452 | 420 | 92.9% | £13.68 | £12.71 to £16.24 |
| [Sanctuary Housing Association](https://jobsdato.com/companies/sanctuary-housing-association) | 207 | 151 | 72.9% | £13.45 | £12.71 to £23.28 |
| [Tesco](https://jobsdato.com/companies/tesco) | 153 | 153 | 100.0% | £14.18 | £13.28 to £15.59 |
| [Asda](https://jobsdato.com/companies/asda) | 147 | 47 | 32.0% | £13.10 | £13.10 to £16.64 |
| [Co-op Group](https://jobsdato.com/companies/co-op-group) | 115 | 78 | 67.8% | £13.47 | £13.04 to £15.73 |
| [B&Q](https://jobsdato.com/companies/b-q) | 101 | 37 | 36.6% | £13.10 | £13.10 to £15.57 |
| [DCK Group](https://jobsdato.com/companies/dck-group) | 94 | 4 | 4.3% | £12.71 | £12.71 to £14.35 |
| [Bupa](https://jobsdato.com/companies/bupa) | 84 | 44 | 52.4% | £13.25 | £12.75 to £61.25 |
| [Nuffield Health](https://jobsdato.com/companies/nuffield-health) | 82 | 35 | 42.7% | £13.10 | £12.84 to £35.00 |
| [Nando’s](https://jobsdato.com/companies/nandos) | 73 | 20 | 27.4% | £12.71 | £8.20 to £14.29 |
| [Priory Group](https://jobsdato.com/companies/priory-group) | 68 | 65 | 95.6% | £13.45 | £12.71 to £65.00 |
| [Circle Health](https://jobsdato.com/companies/circle-health) | 55 | 33 | 60.0% | £18.00 | £12.30 to £50.00 |
| [Pret A Manger](https://jobsdato.com/companies/pret-a-manger) | 49 | 41 | 83.7% | £14.10 | £12.75 to £15.10 |
| [Hilton Worldwide Holdings](https://jobsdato.com/companies/hilton-worldwide-holdings) | 43 | 22 | 51.2% | £13.26 | £12.71 to £20.00 |
| [Swissport International AG](https://jobsdato.com/companies/swissport-international-ag) | 41 | 15 | 36.6% | £12.91 | £12.91 to £15.60 |
| [Busy Bees Nurseries](https://jobsdato.com/companies/busy-bees-nurseries) | 38 | 16 | 42.1% | £12.75 | £12.75 to £17.37 |
| [Stagecoach](https://jobsdato.com/companies/stagecoach) | 34 | 31 | 91.2% | £15.25 | £12.21 to £25.73 |
| [G4S](https://jobsdato.com/companies/g4s) | 34 | 16 | 47.1% | £12.94 | £12.71 to £15.38 |
| [David Lloyd](https://jobsdato.com/companies/david-lloyd) | 30 | 25 | 83.3% | £14.00 | £13.00 to £29.00 |
| [Biffa](https://jobsdato.com/companies/biffa) | 25 | 24 | 96.0% | £16.87 | £12.71 to £22.13 |
| [Marriott International](https://jobsdato.com/companies/marriott-international) | 25 | 16 | 64.0% | £13.42 | £12.71 to £17.42 |
| [Explore Learning](https://jobsdato.com/companies/explore-learning) | 25 | 0 | 0.0% | £8.40 | £8.40 to £8.40 |
| [Serco](https://jobsdato.com/companies/serco) | 24 | 11 | 45.8% | £12.97 | £8.00 to £19.57 |
| [SSP Deutschland](https://jobsdato.com/companies/ssp-deutschland) | 23 | 9 | 39.1% | £12.85 | £12.71 to £15.28 |
| [Vodafone](https://jobsdato.com/companies/vodafone) | 22 | 22 | 100.0% | £13.72 | £13.45 to £15.85 |

## By Role Category

15 role categories with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| Role category | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| Driver | 580 | 526 | 90.7% | £13.68 | £12.21 to £19.46 |
| Retail and Hospitality | 497 | 162 | 32.6% | £12.90 | £8.00 to £20.00 |
| Care and Social Work | 171 | 133 | 77.8% | £13.45 | £12.71 to £39.50 |
| Cleaning and Housekeeping | 139 | 37 | 26.6% | £12.91 | £10.85 to £17.66 |
| Customer Support | 115 | 46 | 40.0% | £13.10 | £12.71 to £15.54 |
| Sales | 102 | 5 | 4.9% | £12.71 | £8.84 to £15.45 |
| Healthcare | 88 | 55 | 62.5% | £13.71 | £12.71 to £65.00 |
| Teaching and Education | 82 | 44 | 53.7% | £13.50 | £8.00 to £50.00 |
| Administrative | 56 | 26 | 46.4% | £13.10 | £8.00 to £37.50 |
| Nursing | 52 | 50 | 96.2% | £20.81 | £12.82 to £35.20 |
| Technician and Trades | 49 | 46 | 93.9% | £17.50 | £9.68 to £24.00 |
| Internship | 47 | 17 | 36.2% | £12.71 | £8.00 to £16.00 |
| Warehouse | 34 | 19 | 55.9% | £13.27 | £12.71 to £15.55 |
| Finance and Accounting | 12 | 11 | 91.7% | £18.50 | £12.02 to £27.00 |
| Manufacturing and Production | 8 | 4 | 50.0% | £13.25 | £12.21 to £16.20 |

## By UK City

Top 20 UK cities with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| City | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| [London](https://jobsdato.com/jobs/london) | 149 | 129 | 86.6% | £14.25 | £8.40 to £65.00 |
| [Edinburgh](https://jobsdato.com/jobs/edinburgh) | 48 | 21 | 43.8% | £13.10 | £12.71 to £17.00 |
| [Manchester](https://jobsdato.com/jobs/manchester) | 47 | 24 | 51.1% | £13.47 | £8.00 to £46.00 |
| [Birmingham](https://jobsdato.com/jobs/birmingham) | 44 | 25 | 56.8% | £13.27 | £12.71 to £36.50 |
| [Glasgow](https://jobsdato.com/jobs/glasgow) | 43 | 28 | 65.1% | £13.68 | £11.56 to £28.00 |
| [Belfast](https://jobsdato.com/jobs/belfast) | 35 | 27 | 77.1% | £13.55 | £12.21 to £22.35 |
| [Bristol](https://jobsdato.com/jobs/bristol) | 29 | 22 | 75.9% | £13.68 | £12.71 to £41.00 |
| Oxford | 25 | 12 | 48.0% | £13.10 | £12.71 to £32.00 |
| [Leeds](https://jobsdato.com/jobs/leeds) | 23 | 14 | 60.9% | £13.68 | £8.40 to £33.00 |
| [Reading](https://jobsdato.com/jobs/reading) | 19 | 12 | 63.2% | £13.47 | £8.00 to £24.00 |
| [Cambridge](https://jobsdato.com/jobs/cambridge) | 18 | 12 | 66.7% | £13.71 | £12.71 to £39.00 |
| Derby | 18 | 10 | 55.6% | £13.21 | £12.02 to £13.86 |
| Leicester | 16 | 10 | 62.5% | £13.56 | £8.00 to £20.90 |
| Southampton | 15 | 11 | 73.3% | £13.68 | £12.71 to £15.59 |
| Worcester | 13 | 9 | 69.2% | £13.27 | £12.71 to £15.34 |
| Poole | 11 | 8 | 72.7% | £14.00 | £13.10 to £19.77 |
| Chester | 11 | 7 | 63.6% | £13.45 | £12.71 to £16.59 |
| Ipswich | 10 | 9 | 90.0% | £13.46 | £13.15 to £17.50 |
| Inverness | 10 | 8 | 80.0% | £14.54 | £11.56 to £20.48 |
| Norwich | 10 | 8 | 80.0% | £13.68 | £8.00 to £16.02 |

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
Source: RoleFinder UK Hourly Pay vs. April 2027 National Living Wage dataset (https://jobsdato.com/data/uk-hourly-pay-2027), snapshot 2026-12-20, CC BY 4.0.
```

BibTeX:

```bibtex
@dataset{rolefinder_uk_hourly_pay_2027,
  author       = {{RoleFinder (jobsdato.com)}},
  title        = {{UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset}},
  year         = {2026},
  version      = {2026-12-20},
  publisher    = {RoleFinder},
  url          = {https://jobsdato.com/data/uk-hourly-pay-2027},
  license      = {CC-BY-4.0}
}
```
