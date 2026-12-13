# UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset

A daily-updated open dataset comparing advertised starting hourly wages in active UK GBP job ads against the **£13.21/hr** National Living Wage (age 21+) taking effect on **1 April 2027** (and **£11.27/hr** for ages 18 to 20). Published by [RoleFinder (jobsdato.com)](https://jobsdato.com/data/uk-hourly-pay-2027) under **CC BY 4.0**.

## Latest Snapshot

- **Snapshot date:** 13 December 2026 (`2026-12-13T19:30:16Z`)
- **Active UK hourly GBP ads counted:** 2,327 across 123 employers
- **Starting at £13.21/hr or more (April 2027 NLW):** **60.9%** (1,416 of 2,327 roles)
- **Top of pay range reaching £13.21/hr+:** 63.3% (1,473 roles)
- **Starting at £11.27/hr+ (April 2027 age 18 to 20 rate):** 97.2% (2,261 roles)
- **Starting hourly pay distribution:** median **£13.50/hr** (25th to 75th percentile: £13.00 to £14.31; min £5.00, max £92.05)
- **Retail and Hospitality gap:** only **28.9%** (144 of 498, median £13.00/hr) currently start at £13.21/hr or above (71.1% start below the April 2027 floor)
- **Sector contrast:** Healthcare is at **53.3%** (75 roles, median £13.70), while Care and Social Work sits at **64.2%** (134 roles) and Customer Support at **30.0%** (100 roles)
- **Major high-volume consumer employers:** Asda (31.4% of 175, median £13.10), B&Q (34.0% of 97, median £13.10), Nando’s (22.9% of 83, median £12.90), Bupa (49.4% of 87, median £13.20), Moto Hospitality (17.2% of 29, median £12.90)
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
| [Royal Mail](https://jobsdato.com/companies/royal-mail) | 337 | 320 | 95.0% | £13.68 | £12.71 to £16.24 |
| [Asda](https://jobsdato.com/companies/asda) | 175 | 55 | 31.4% | £13.10 | £13.00 to £17.17 |
| [Tesco](https://jobsdato.com/companies/tesco) | 126 | 126 | 100.0% | £13.70 | £13.28 to £15.59 |
| [Co-op Group](https://jobsdato.com/companies/co-op-group) | 117 | 60 | 51.3% | £13.24 | £13.04 to £17.02 |
| [DCK Group](https://jobsdato.com/companies/dck-group) | 115 | 13 | 11.3% | £12.71 | £12.71 to £14.71 |
| [B&Q](https://jobsdato.com/companies/b-q) | 97 | 33 | 34.0% | £13.10 | £13.00 to £15.57 |
| [Bupa](https://jobsdato.com/companies/bupa) | 87 | 43 | 49.4% | £13.20 | £12.00 to £61.25 |
| [Nando’s](https://jobsdato.com/companies/nandos) | 83 | 19 | 22.9% | £12.90 | £8.20 to £14.00 |
| [Priory Group](https://jobsdato.com/companies/priory-group) | 68 | 64 | 94.1% | £13.45 | £12.71 to £92.05 |
| [Sanctuary Housing Association](https://jobsdato.com/companies/sanctuary-housing-association) | 65 | 54 | 83.1% | £13.56 | £12.71 to £21.69 |
| [Nuffield Health](https://jobsdato.com/companies/nuffield-health) | 56 | 15 | 26.8% | £13.10 | £12.84 to £30.00 |
| [Pret A Manger](https://jobsdato.com/companies/pret-a-manger) | 47 | 34 | 72.3% | £14.10 | £12.75 to £15.25 |
| [G4S](https://jobsdato.com/companies/g4s) | 45 | 17 | 37.8% | £12.92 | £12.71 to £16.52 |
| [Circle Health](https://jobsdato.com/companies/circle-health) | 44 | 21 | 47.7% | £13.00 | £12.30 to £35.00 |
| [Hilton Worldwide Holdings](https://jobsdato.com/companies/hilton-worldwide-holdings) | 39 | 20 | 51.3% | £13.26 | £12.71 to £15.00 |
| [Stagecoach](https://jobsdato.com/companies/stagecoach) | 36 | 33 | 91.7% | £15.00 | £12.21 to £25.73 |
| [David Lloyd](https://jobsdato.com/companies/david-lloyd) | 36 | 29 | 80.6% | £14.00 | £13.00 to £20.00 |
| [Biffa](https://jobsdato.com/companies/biffa) | 34 | 33 | 97.1% | £16.89 | £12.71 to £22.13 |
| [Busy Bees Nurseries](https://jobsdato.com/companies/busy-bees-nurseries) | 31 | 14 | 45.2% | £12.75 | £12.75 to £17.37 |
| [Moto Hospitality](https://jobsdato.com/companies/moto-hospitality) | 29 | 5 | 17.2% | £12.90 | £12.90 to £14.90 |
| [Explore Learning](https://jobsdato.com/companies/explore-learning) | 27 | 0 | 0.0% | £8.40 | £8.00 to £8.40 |
| [Travelex](https://jobsdato.com/companies/travelex) | 26 | 26 | 100.0% | £13.50 | £13.50 to £14.00 |
| [ABM UK](https://jobsdato.com/companies/abm-uk) | 25 | 20 | 80.0% | £13.75 | £12.71 to £20.89 |
| [EMED Group](https://jobsdato.com/companies/emed-group) | 24 | 6 | 25.0% | £13.00 | £12.71 to £15.02 |
| [Marriott International](https://jobsdato.com/companies/marriott-international) | 21 | 13 | 61.9% | £13.52 | £12.71 to £17.24 |

## By Role Category

16 role categories with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| Role category | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| Driver | 502 | 436 | 86.9% | £13.68 | £5.00 to £21.40 |
| Retail and Hospitality | 498 | 144 | 28.9% | £13.00 | £8.00 to £17.30 |
| Care and Social Work | 134 | 86 | 64.2% | £13.30 | £8.00 to £39.50 |
| Sales | 126 | 9 | 7.1% | £12.71 | £8.84 to £15.45 |
| Cleaning and Housekeeping | 107 | 40 | 37.4% | £13.00 | £10.85 to £17.66 |
| Customer Support | 100 | 30 | 30.0% | £13.10 | £10.00 to £15.10 |
| Teaching and Education | 77 | 33 | 42.9% | £12.75 | £8.00 to £56.96 |
| Healthcare | 75 | 40 | 53.3% | £13.70 | £8.00 to £70.00 |
| Internship | 56 | 15 | 26.8% | £10.89 | £8.00 to £16.14 |
| Technician and Trades | 49 | 47 | 95.9% | £18.00 | £9.68 to £24.00 |
| Administrative | 47 | 20 | 42.6% | £13.10 | £8.00 to £37.50 |
| Warehouse | 38 | 19 | 50.0% | £13.21 | £12.71 to £15.55 |
| Nursing | 33 | 32 | 97.0% | £20.00 | £12.95 to £35.20 |
| Finance and Accounting | 12 | 11 | 91.7% | £22.50 | £13.00 to £22.50 |
| Manufacturing and Production | 6 | 4 | 66.7% | £13.85 | £12.21 to £16.20 |
| Operations and Supply Chain | 5 | 4 | 80.0% | £16.57 | £9.00 to £35.88 |

## By UK City

Top 20 UK cities with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| City | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| [London](https://jobsdato.com/jobs/london) | 185 | 156 | 84.3% | £14.40 | £8.40 to £65.00 |
| [Glasgow](https://jobsdato.com/jobs/glasgow) | 46 | 24 | 52.2% | £13.28 | £8.00 to £22.00 |
| [Manchester](https://jobsdato.com/jobs/manchester) | 43 | 28 | 65.1% | £13.68 | £8.00 to £19.06 |
| [Bristol](https://jobsdato.com/jobs/bristol) | 39 | 26 | 66.7% | £13.54 | £12.71 to £21.50 |
| [Edinburgh](https://jobsdato.com/jobs/edinburgh) | 38 | 21 | 55.3% | £13.30 | £12.71 to £17.00 |
| [Birmingham](https://jobsdato.com/jobs/birmingham) | 28 | 17 | 60.7% | £13.27 | £12.71 to £17.00 |
| [Belfast](https://jobsdato.com/jobs/belfast) | 27 | 18 | 66.7% | £13.45 | £11.56 to £70.00 |
| Oxford | 25 | 8 | 32.0% | £12.92 | £8.00 to £25.73 |
| [Leeds](https://jobsdato.com/jobs/leeds) | 23 | 15 | 65.2% | £13.68 | £8.40 to £37.00 |
| [Cambridge](https://jobsdato.com/jobs/cambridge) | 20 | 12 | 60.0% | £13.28 | £12.81 to £39.00 |
| [Reading](https://jobsdato.com/jobs/reading) | 19 | 10 | 52.6% | £13.24 | £8.00 to £24.00 |
| Leicester | 15 | 8 | 53.3% | £13.68 | £8.00 to £20.59 |
| Inverness | 13 | 8 | 61.5% | £13.45 | £11.56 to £20.48 |
| Nottingham | 13 | 8 | 61.5% | £13.28 | £12.71 to £37.50 |
| Southampton | 12 | 10 | 83.3% | £13.68 | £12.71 to £22.00 |
| Brighton | 12 | 8 | 66.7% | £14.54 | £8.20 to £35.00 |
| Milton Keynes | 12 | 7 | 58.3% | £13.70 | £8.40 to £19.00 |
| Poole | 11 | 6 | 54.5% | £13.68 | £13.10 to £20.00 |
| Newtownabbey | 11 | 3 | 27.3% | £13.10 | £12.71 to £13.68 |
| Exeter | 10 | 7 | 70.0% | £14.87 | £12.71 to £24.10 |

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
Source: RoleFinder UK Hourly Pay vs. April 2027 National Living Wage dataset (https://jobsdato.com/data/uk-hourly-pay-2027), snapshot 2026-12-13, CC BY 4.0.
```

BibTeX:

```bibtex
@dataset{rolefinder_uk_hourly_pay_2027,
  author       = {{RoleFinder (jobsdato.com)}},
  title        = {{UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset}},
  year         = {2026},
  version      = {2026-12-13},
  publisher    = {RoleFinder},
  url          = {https://jobsdato.com/data/uk-hourly-pay-2027},
  license      = {CC-BY-4.0}
}
```
