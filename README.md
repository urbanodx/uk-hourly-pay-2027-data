# UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset

A daily-updated open dataset comparing advertised starting hourly wages in active UK GBP job ads against the **£13.21/hr** National Living Wage (age 21+) taking effect on **1 April 2027** (and **£11.27/hr** for ages 18 to 20). Published by [RoleFinder (jobsdato.com)](https://jobsdato.com/data/uk-hourly-pay-2027) under **CC BY 4.0**.

## Latest Snapshot

- **Snapshot date:** 7 December 2026 (`2026-12-07T18:41:06Z`)
- **Active UK hourly GBP ads counted:** 2,584 across 121 employers
- **Starting at £13.21/hr or more (April 2027 NLW):** **65.3%** (1,688 of 2,584 roles)
- **Top of pay range reaching £13.21/hr+:** 67.6% (1,746 roles)
- **Starting at £11.27/hr+ (April 2027 age 18 to 20 rate):** 97.0% (2,507 roles)
- **Starting hourly pay distribution:** median **£13.68/hr** (25th to 75th percentile: £13.00 to £16.96; min £5.00, max £195.00)
- **Retail and Hospitality gap:** only **28.8%** (134 of 466, median £13.00/hr) currently start at £13.21/hr or above (71.2% start below the April 2027 floor)
- **Sector contrast:** Healthcare is at **91.9%** (432 roles, median £27.00), while Care and Social Work sits at **62.9%** (132 roles) and Customer Support at **30.7%** (127 roles)
- **Major high-volume consumer employers:** Asda (34.2% of 190, median £13.10), B&Q (38.9% of 126, median £13.10), Nando’s (20.8% of 96, median £13.00), Bupa (50.6% of 83, median £13.25), Moto Hospitality (15.2% of 33, median £13.00)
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
| [Pulse Healthcare](https://jobsdato.com/companies/pulse-healthcare) | 482 | 469 | 97.3% | £28.00 | £5.00 to £195.00 |
| [Royal Mail](https://jobsdato.com/companies/royal-mail) | 237 | 224 | 94.5% | £13.68 | £12.71 to £16.24 |
| [Asda](https://jobsdato.com/companies/asda) | 190 | 65 | 34.2% | £13.10 | £13.00 to £17.00 |
| [Co-op Group](https://jobsdato.com/companies/co-op-group) | 139 | 82 | 59.0% | £13.24 | £13.04 to £17.02 |
| [B&Q](https://jobsdato.com/companies/b-q) | 126 | 49 | 38.9% | £13.10 | £13.00 to £15.57 |
| [DCK Group](https://jobsdato.com/companies/dck-group) | 118 | 16 | 13.6% | £12.71 | £12.71 to £14.71 |
| [Nando’s](https://jobsdato.com/companies/nandos) | 96 | 20 | 20.8% | £13.00 | £12.71 to £14.00 |
| [Bupa](https://jobsdato.com/companies/bupa) | 83 | 42 | 50.6% | £13.25 | £12.00 to £61.25 |
| [Priory Group](https://jobsdato.com/companies/priory-group) | 79 | 76 | 96.2% | £13.45 | £12.71 to £92.05 |
| [Pret A Manger](https://jobsdato.com/companies/pret-a-manger) | 66 | 49 | 74.2% | £13.82 | £12.75 to £15.25 |
| [Sanctuary Housing Association](https://jobsdato.com/companies/sanctuary-housing-association) | 44 | 37 | 84.1% | £13.87 | £12.71 to £16.59 |
| [Nuffield Health](https://jobsdato.com/companies/nuffield-health) | 40 | 4 | 10.0% | £13.00 | £12.84 to £30.00 |
| [G4S](https://jobsdato.com/companies/g4s) | 37 | 24 | 64.9% | £14.09 | £12.71 to £16.52 |
| [Biffa](https://jobsdato.com/companies/biffa) | 36 | 34 | 94.4% | £16.88 | £12.91 to £22.13 |
| [Stagecoach](https://jobsdato.com/companies/stagecoach) | 35 | 31 | 88.6% | £15.00 | £12.21 to £25.73 |
| [Busy Bees Nurseries](https://jobsdato.com/companies/busy-bees-nurseries) | 34 | 12 | 35.3% | £12.75 | £12.75 to £16.50 |
| [Moto Hospitality](https://jobsdato.com/companies/moto-hospitality) | 33 | 5 | 15.2% | £13.00 | £12.90 to £14.90 |
| [Liquid Personnel](https://jobsdato.com/companies/liquid-personnel) | 32 | 32 | 100.0% | £35.00 | £14.00 to £46.00 |
| [Tesco](https://jobsdato.com/companies/tesco) | 32 | 32 | 100.0% | £13.70 | £13.28 to £15.59 |
| [Swissport International AG](https://jobsdato.com/companies/swissport-international-ag) | 31 | 17 | 54.8% | £13.49 | £12.91 to £15.60 |
| [Explore Learning](https://jobsdato.com/companies/explore-learning) | 31 | 0 | 0.0% | £8.40 | £8.00 to £8.40 |
| [Travelex](https://jobsdato.com/companies/travelex) | 30 | 30 | 100.0% | £14.00 | £13.50 to £14.00 |
| [LMP Group](https://jobsdato.com/companies/lmp-group) | 24 | 1 | 4.2% | £8.00 | £8.00 to £14.00 |
| [FedEx](https://jobsdato.com/companies/fedex-32798a) | 23 | 23 | 100.0% | £15.00 | £13.29 to £22.00 |
| [ABM UK](https://jobsdato.com/companies/abm-uk) | 21 | 16 | 76.2% | £13.60 | £12.71 to £20.89 |

## By Role Category

18 role categories with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| Role category | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| Retail and Hospitality | 466 | 134 | 28.8% | £13.00 | £8.50 to £35.00 |
| Healthcare | 432 | 397 | 91.9% | £27.00 | £5.00 to £125.00 |
| Driver | 409 | 334 | 81.7% | £13.68 | £5.00 to £21.40 |
| Care and Social Work | 132 | 83 | 62.9% | £13.45 | £8.00 to £38.00 |
| Customer Support | 127 | 39 | 30.7% | £13.10 | £8.00 to £15.10 |
| Sales | 120 | 9 | 7.5% | £12.71 | £11.56 to £14.80 |
| Cleaning and Housekeeping | 91 | 42 | 46.2% | £13.10 | £12.00 to £17.66 |
| Teaching and Education | 83 | 32 | 38.6% | £8.58 | £8.00 to £56.96 |
| Internship | 62 | 19 | 30.6% | £10.00 | £8.00 to £16.14 |
| Technician and Trades | 46 | 44 | 95.7% | £20.57 | £5.00 to £27.00 |
| Research and Science | 35 | 33 | 94.3% | £25.00 | £12.91 to £55.00 |
| Administrative | 35 | 18 | 51.4% | £13.47 | £9.00 to £22.00 |
| Warehouse | 34 | 17 | 50.0% | £13.16 | £12.71 to £16.00 |
| Nursing | 28 | 28 | 100.0% | £20.79 | £17.50 to £35.20 |
| Consultant | 20 | 20 | 100.0% | £90.00 | £45.00 to £195.00 |
| Finance and Accounting | 7 | 6 | 85.7% | £22.50 | £13.00 to £22.50 |
| Manufacturing and Production | 7 | 4 | 57.1% | £14.00 | £12.21 to £19.00 |
| Operations and Supply Chain | 5 | 3 | 60.0% | £13.71 | £9.00 to £28.00 |

## By UK City

Top 20 UK cities with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| City | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| [London](https://jobsdato.com/jobs/london) | 528 | 485 | 91.9% | £24.00 | £5.00 to £195.00 |
| [Manchester](https://jobsdato.com/jobs/manchester) | 78 | 62 | 79.5% | £14.52 | £9.00 to £90.00 |
| [Birmingham](https://jobsdato.com/jobs/birmingham) | 57 | 44 | 77.2% | £15.59 | £8.00 to £120.00 |
| [Edinburgh](https://jobsdato.com/jobs/edinburgh) | 49 | 22 | 44.9% | £13.04 | £12.71 to £50.00 |
| [Bristol](https://jobsdato.com/jobs/bristol) | 38 | 33 | 86.8% | £14.99 | £12.71 to £41.00 |
| [Belfast](https://jobsdato.com/jobs/belfast) | 37 | 24 | 64.9% | £13.57 | £11.56 to £70.00 |
| [Glasgow](https://jobsdato.com/jobs/glasgow) | 35 | 22 | 62.9% | £13.68 | £8.00 to £90.00 |
| [Leeds](https://jobsdato.com/jobs/leeds) | 33 | 27 | 81.8% | £15.08 | £8.40 to £55.00 |
| [Cambridge](https://jobsdato.com/jobs/cambridge) | 25 | 18 | 72.0% | £13.28 | £12.81 to £45.00 |
| [Reading](https://jobsdato.com/jobs/reading) | 18 | 12 | 66.7% | £13.79 | £8.00 to £38.00 |
| [Cardiff](https://jobsdato.com/jobs/cardiff) | 12 | 10 | 83.3% | £24.74 | £12.71 to £90.00 |
| Brighton | 12 | 9 | 75.0% | £24.86 | £12.71 to £35.00 |
| Norwich | 12 | 7 | 58.3% | £13.64 | £8.00 to £17.00 |
| Inverness | 11 | 7 | 63.6% | £13.45 | £12.71 to £16.87 |
| Nottingham | 11 | 5 | 45.5% | £13.18 | £8.00 to £14.48 |
| Newtownabbey | 11 | 4 | 36.4% | £13.10 | £12.71 to £13.95 |
| Southampton | 10 | 8 | 80.0% | £13.68 | £12.71 to £70.00 |
| Carlisle | 10 | 6 | 60.0% | £13.51 | £12.71 to £19.00 |
| Leicester | 10 | 6 | 60.0% | £14.09 | £8.00 to £20.59 |
| Poole | 10 | 6 | 60.0% | £13.49 | £12.71 to £20.00 |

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
Source: RoleFinder UK Hourly Pay vs. April 2027 National Living Wage dataset (https://jobsdato.com/data/uk-hourly-pay-2027), snapshot 2026-12-07, CC BY 4.0.
```

BibTeX:

```bibtex
@dataset{rolefinder_uk_hourly_pay_2027,
  author       = {{RoleFinder (jobsdato.com)}},
  title        = {{UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset}},
  year         = {2026},
  version      = {2026-12-07},
  publisher    = {RoleFinder},
  url          = {https://jobsdato.com/data/uk-hourly-pay-2027},
  license      = {CC-BY-4.0}
}
```
