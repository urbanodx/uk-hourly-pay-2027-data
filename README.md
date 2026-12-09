# UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset

A daily-updated open dataset comparing advertised starting hourly wages in active UK GBP job ads against the **£13.21/hr** National Living Wage (age 21+) taking effect on **1 April 2027** (and **£11.27/hr** for ages 18 to 20). Published by [RoleFinder (jobsdato.com)](https://jobsdato.com/data/uk-hourly-pay-2027) under **CC BY 4.0**.

## Latest Snapshot

- **Snapshot date:** 9 December 2026 (`2026-12-09T20:08:22Z`)
- **Active UK hourly GBP ads counted:** 2,298 across 122 employers
- **Starting at £13.21/hr or more (April 2027 NLW):** **58.7%** (1,348 of 2,298 roles)
- **Top of pay range reaching £13.21/hr+:** 60.7% (1,394 roles)
- **Starting at £11.27/hr+ (April 2027 age 18 to 20 rate):** 96.2% (2,211 roles)
- **Starting hourly pay distribution:** median **£13.45/hr** (25th to 75th percentile: £13.00 to £14.21; min £5.00, max £92.05)
- **Retail and Hospitality gap:** only **30.0%** (146 of 486, median £13.00/hr) currently start at £13.21/hr or above (70.0% start below the April 2027 floor)
- **Sector contrast:** Healthcare is at **49.2%** (61 roles, median £13.10), while Care and Social Work sits at **64.8%** (122 roles) and Customer Support at **31.5%** (143 roles)
- **Major high-volume consumer employers:** Asda (31.2% of 192, median £13.10), B&Q (38.6% of 140, median £13.10), Nando’s (18.3% of 82, median £13.00), BUPA (50.0% of 72, median £13.22), Moto Hospitality (15.6% of 32, median £13.00)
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
| [Royal Mail](https://jobsdato.com/companies/royal-mail) | 316 | 299 | 94.6% | £13.68 | £12.71 to £16.24 |
| [Asda](https://jobsdato.com/companies/asda) | 192 | 60 | 31.2% | £13.10 | £13.00 to £17.17 |
| [B&Q](https://jobsdato.com/companies/b-q) | 140 | 54 | 38.6% | £13.10 | £13.00 to £15.57 |
| [Co-op Group](https://jobsdato.com/companies/co-op-group) | 123 | 67 | 54.5% | £13.24 | £13.04 to £17.02 |
| [DCK Group](https://jobsdato.com/companies/dck-group) | 115 | 14 | 12.2% | £12.71 | £12.71 to £14.71 |
| [Tesco](https://jobsdato.com/companies/tesco) | 88 | 88 | 100.0% | £13.49 | £13.28 to £15.59 |
| [Nando’s](https://jobsdato.com/companies/nandos) | 82 | 15 | 18.3% | £13.00 | £12.71 to £14.00 |
| [BUPA](https://jobsdato.com/companies/bupa) | 72 | 36 | 50.0% | £13.22 | £12.00 to £61.25 |
| [Priory Group](https://jobsdato.com/companies/priory-group) | 70 | 65 | 92.9% | £13.45 | £12.71 to £92.05 |
| [Sanctuary Housing Association](https://jobsdato.com/companies/sanctuary-housing-association) | 61 | 51 | 83.6% | £13.76 | £12.71 to £21.69 |
| [Pret A Manger](https://jobsdato.com/companies/pret-a-manger) | 53 | 37 | 69.8% | £14.10 | £12.75 to £15.25 |
| [Nuffield Health](https://jobsdato.com/companies/nuffield-health) | 48 | 7 | 14.6% | £13.00 | £12.84 to £30.00 |
| [G4S](https://jobsdato.com/companies/g4s) | 44 | 21 | 47.7% | £13.01 | £12.71 to £16.52 |
| [Busy Bees Nurseries](https://jobsdato.com/companies/busy-bees-nurseries) | 36 | 14 | 38.9% | £12.75 | £12.75 to £17.37 |
| [Biffa](https://jobsdato.com/companies/biffa) | 34 | 34 | 100.0% | £16.88 | £14.00 to £22.13 |
| [Stagecoach](https://jobsdato.com/companies/stagecoach) | 32 | 29 | 90.6% | £15.00 | £12.21 to £25.73 |
| [Moto Hospitality](https://jobsdato.com/companies/moto-hospitality) | 32 | 5 | 15.6% | £13.00 | £12.90 to £14.90 |
| [Hilton Worldwide Holdings](https://jobsdato.com/companies/hilton-worldwide-holdings) | 31 | 17 | 54.8% | £13.26 | £12.71 to £15.00 |
| [Explore Learning](https://jobsdato.com/companies/explore-learning) | 30 | 0 | 0.0% | £8.40 | £8.00 to £8.40 |
| [Circle Health](https://jobsdato.com/companies/circle-health) | 29 | 9 | 31.0% | £12.79 | £12.30 to £35.00 |
| [Travelex](https://jobsdato.com/companies/travelex) | 28 | 28 | 100.0% | £14.00 | £13.50 to £14.00 |
| [Swissport International AG](https://jobsdato.com/companies/swissport-international-ag) | 28 | 15 | 53.6% | £13.35 | £12.91 to £15.60 |
| [LMP Group](https://jobsdato.com/companies/lmp-group) | 27 | 1 | 3.7% | £8.00 | £8.00 to £14.00 |
| [Specsavers](https://jobsdato.com/companies/specsavers) | 26 | 0 | 0.0% | £9.10 | £8.00 to £12.91 |
| [FedEx](https://jobsdato.com/companies/fedex) | 25 | 25 | 100.0% | £14.00 | £13.29 to £22.00 |

## By Role Category

16 role categories with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| Role category | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| Retail and Hospitality | 486 | 146 | 30.0% | £13.00 | £8.00 to £35.00 |
| Driver | 477 | 405 | 84.9% | £13.68 | £5.00 to £21.40 |
| Customer Support | 143 | 45 | 31.5% | £13.10 | £8.00 to £15.10 |
| Sales | 125 | 9 | 7.2% | £12.71 | £8.84 to £14.35 |
| Care and Social Work | 122 | 79 | 64.8% | £13.45 | £8.00 to £39.50 |
| Cleaning and Housekeeping | 102 | 41 | 40.2% | £13.00 | £12.00 to £17.66 |
| Teaching and Education | 80 | 30 | 37.5% | £8.49 | £8.00 to £56.96 |
| Internship | 76 | 19 | 25.0% | £9.00 | £8.00 to £16.14 |
| Healthcare | 61 | 30 | 49.2% | £13.10 | £8.00 to £70.00 |
| Technician and Trades | 43 | 42 | 97.7% | £19.00 | £12.91 to £27.00 |
| Administrative | 38 | 19 | 50.0% | £13.24 | £9.00 to £37.50 |
| Warehouse | 35 | 18 | 51.4% | £13.25 | £12.71 to £16.00 |
| Nursing | 25 | 24 | 96.0% | £20.80 | £12.95 to £35.20 |
| Finance and Accounting | 12 | 10 | 83.3% | £22.50 | £12.84 to £22.50 |
| Operations and Supply Chain | 6 | 4 | 66.7% | £15.14 | £9.00 to £17.07 |
| Manufacturing and Production | 5 | 3 | 60.0% | £14.00 | £12.21 to £16.20 |

## By UK City

Top 20 UK cities with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| City | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| [London](https://jobsdato.com/jobs/london) | 178 | 148 | 83.1% | £14.67 | £8.40 to £65.00 |
| [Manchester](https://jobsdato.com/jobs/manchester) | 44 | 28 | 63.6% | £13.70 | £8.00 to £19.06 |
| [Edinburgh](https://jobsdato.com/jobs/edinburgh) | 42 | 16 | 38.1% | £12.96 | £12.71 to £17.00 |
| [Glasgow](https://jobsdato.com/jobs/glasgow) | 36 | 18 | 50.0% | £13.19 | £8.00 to £20.59 |
| [Birmingham](https://jobsdato.com/jobs/birmingham) | 35 | 22 | 62.9% | £13.45 | £8.00 to £17.00 |
| [Bristol](https://jobsdato.com/jobs/bristol) | 33 | 24 | 72.7% | £13.64 | £8.20 to £21.50 |
| [Belfast](https://jobsdato.com/jobs/belfast) | 26 | 14 | 53.8% | £13.36 | £11.56 to £70.00 |
| [Cambridge](https://jobsdato.com/jobs/cambridge) | 24 | 16 | 66.7% | £13.28 | £12.81 to £39.00 |
| [Leeds](https://jobsdato.com/jobs/leeds) | 21 | 14 | 66.7% | £14.00 | £8.40 to £37.00 |
| [Reading](https://jobsdato.com/jobs/reading) | 18 | 9 | 50.0% | £13.27 | £8.00 to £24.00 |
| Brighton | 15 | 11 | 73.3% | £14.71 | £8.20 to £35.00 |
| Oxford | 15 | 5 | 33.3% | £12.92 | £8.00 to £25.73 |
| Leicester | 14 | 7 | 50.0% | £13.39 | £8.00 to £20.59 |
| Milton Keynes | 12 | 7 | 58.3% | £13.73 | £8.40 to £19.00 |
| Nottingham | 12 | 6 | 50.0% | £13.23 | £8.00 to £37.50 |
| Southampton | 11 | 10 | 90.9% | £13.68 | £12.71 to £22.00 |
| Poole | 10 | 5 | 50.0% | £13.39 | £13.04 to £20.00 |
| Newtownabbey | 10 | 3 | 30.0% | £13.10 | £12.71 to £13.68 |
| Derby | 9 | 5 | 55.6% | £13.27 | £12.84 to £13.86 |
| Ipswich | 9 | 4 | 44.4% | £13.00 | £9.00 to £17.50 |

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
Source: RoleFinder UK Hourly Pay vs. April 2027 National Living Wage dataset (https://jobsdato.com/data/uk-hourly-pay-2027), snapshot 2026-12-09, CC BY 4.0.
```

BibTeX:

```bibtex
@dataset{rolefinder_uk_hourly_pay_2027,
  author       = {{RoleFinder (jobsdato.com)}},
  title        = {{UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset}},
  year         = {2026},
  version      = {2026-12-09},
  publisher    = {RoleFinder},
  url          = {https://jobsdato.com/data/uk-hourly-pay-2027},
  license      = {CC-BY-4.0}
}
```
