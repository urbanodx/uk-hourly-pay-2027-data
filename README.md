# UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset

A daily-updated open dataset comparing advertised starting hourly wages in active UK GBP job ads against the **£13.21/hr** National Living Wage (age 21+) taking effect on **1 April 2027** (and **£11.27/hr** for ages 18 to 20). Published by [RoleFinder (jobsdato.com)](https://jobsdato.com/data/uk-hourly-pay-2027) under **CC BY 4.0**.

## Latest Snapshot

- **Snapshot date:** 17 December 2026 (`2026-12-17T12:24:38Z`)
- **Active UK hourly GBP ads counted:** 2,483 across 131 employers
- **Starting at £13.21/hr or more (April 2027 NLW):** **66.0%** (1,640 of 2,483 roles)
- **Top of pay range reaching £13.21/hr+:** 68.0% (1,689 roles)
- **Starting at £11.27/hr+ (April 2027 age 18 to 20 rate):** 97.5% (2,420 roles)
- **Starting hourly pay distribution:** median **£13.68/hr** (25th to 75th percentile: £13.10 to £14.35; min £5.00, max £92.05)
- **Retail and Hospitality gap:** only **37.2%** (162 of 436, median £13.04/hr) currently start at £13.21/hr or above (62.8% start below the April 2027 floor)
- **Sector contrast:** Healthcare is at **60.9%** (87 roles, median £13.70), while Care and Social Work sits at **71.7%** (159 roles) and Customer Support at **37.2%** (121 roles)
- **Major high-volume consumer employers:** Asda (30.5% of 167, median £13.10), B&Q (34.5% of 110, median £13.10), Nando’s (28.0% of 75, median £12.71), Bupa (47.8% of 92, median £13.15)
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
| [Royal Mail](https://jobsdato.com/companies/royal-mail) | 414 | 392 | 94.7% | £13.68 | £12.71 to £16.24 |
| [Tesco](https://jobsdato.com/companies/tesco) | 171 | 171 | 100.0% | £13.70 | £13.28 to £15.59 |
| [Asda](https://jobsdato.com/companies/asda) | 167 | 51 | 30.5% | £13.10 | £13.00 to £16.64 |
| [Sanctuary Housing Association](https://jobsdato.com/companies/sanctuary-housing-association) | 138 | 106 | 76.8% | £13.45 | £12.71 to £23.15 |
| [B&Q](https://jobsdato.com/companies/b-q) | 110 | 38 | 34.5% | £13.10 | £13.00 to £15.57 |
| [Co-op Group](https://jobsdato.com/companies/co-op-group) | 108 | 77 | 71.3% | £13.47 | £13.04 to £15.27 |
| [Bupa](https://jobsdato.com/companies/bupa) | 92 | 44 | 47.8% | £13.15 | £12.75 to £61.25 |
| [Nando’s](https://jobsdato.com/companies/nandos) | 75 | 21 | 28.0% | £12.71 | £8.20 to £13.99 |
| [Priory Group](https://jobsdato.com/companies/priory-group) | 70 | 67 | 95.7% | £13.45 | £12.71 to £92.05 |
| [Nuffield Health](https://jobsdato.com/companies/nuffield-health) | 66 | 27 | 40.9% | £13.10 | £12.84 to £33.00 |
| [Pret A Manger](https://jobsdato.com/companies/pret-a-manger) | 55 | 45 | 81.8% | £13.85 | £12.75 to £15.10 |
| [DCK Group](https://jobsdato.com/companies/dck-group) | 55 | 2 | 3.6% | £12.71 | £12.71 to £14.35 |
| [Circle Health](https://jobsdato.com/companies/circle-health) | 53 | 30 | 56.6% | £17.00 | £12.30 to £50.00 |
| [Swissport International AG](https://jobsdato.com/companies/swissport-international-ag) | 43 | 15 | 34.9% | £12.91 | £12.91 to £15.60 |
| [Hilton Worldwide Holdings](https://jobsdato.com/companies/hilton-worldwide-holdings) | 41 | 21 | 51.2% | £13.26 | £12.71 to £15.73 |
| [Busy Bees Nurseries](https://jobsdato.com/companies/busy-bees-nurseries) | 40 | 16 | 40.0% | £12.75 | £12.75 to £17.37 |
| [G4S](https://jobsdato.com/companies/g4s) | 38 | 15 | 39.5% | £12.92 | £12.71 to £15.38 |
| [David Lloyd](https://jobsdato.com/companies/david-lloyd) | 33 | 29 | 87.9% | £13.70 | £13.00 to £20.00 |
| [Explore Learning](https://jobsdato.com/companies/explore-learning) | 31 | 0 | 0.0% | £8.40 | £8.00 to £8.40 |
| [Biffa](https://jobsdato.com/companies/biffa) | 30 | 29 | 96.7% | £16.87 | £12.71 to £22.13 |
| [Stagecoach](https://jobsdato.com/companies/stagecoach) | 30 | 28 | 93.3% | £15.62 | £12.21 to £25.73 |
| [Marriott International](https://jobsdato.com/companies/marriott-international) | 28 | 19 | 67.9% | £13.57 | £12.71 to £17.24 |
| [Vodafone](https://jobsdato.com/companies/vodafone) | 24 | 24 | 100.0% | £13.72 | £13.45 to £14.80 |
| [SSP Deutschland](https://jobsdato.com/companies/ssp-deutschland) | 22 | 8 | 36.4% | £12.85 | £12.71 to £13.75 |
| [ABM UK](https://jobsdato.com/companies/abm-uk) | 21 | 17 | 81.0% | £14.06 | £12.71 to £17.66 |

## By Role Category

15 role categories with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| Role category | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| Driver | 559 | 506 | 90.5% | £13.68 | £5.00 to £21.40 |
| Retail and Hospitality | 436 | 162 | 37.2% | £13.04 | £8.00 to £17.30 |
| Care and Social Work | 159 | 114 | 71.7% | £13.45 | £12.71 to £39.50 |
| Customer Support | 121 | 45 | 37.2% | £13.10 | £12.71 to £15.54 |
| Cleaning and Housekeeping | 121 | 42 | 34.7% | £12.92 | £10.85 to £17.66 |
| Healthcare | 87 | 53 | 60.9% | £13.70 | £12.71 to £65.00 |
| Teaching and Education | 82 | 37 | 45.1% | £12.75 | £8.00 to £50.00 |
| Sales | 64 | 6 | 9.4% | £12.71 | £8.84 to £15.45 |
| Administrative | 55 | 27 | 49.1% | £13.13 | £8.00 to £37.50 |
| Technician and Trades | 51 | 48 | 94.1% | £17.50 | £9.68 to £24.00 |
| Internship | 46 | 12 | 26.1% | £11.63 | £8.00 to £16.00 |
| Nursing | 38 | 37 | 97.4% | £20.00 | £12.95 to £35.20 |
| Warehouse | 36 | 19 | 52.8% | £13.23 | £12.71 to £15.55 |
| Finance and Accounting | 13 | 12 | 92.3% | £22.50 | £12.02 to £22.50 |
| Manufacturing and Production | 6 | 3 | 50.0% | £13.21 | £12.21 to £16.20 |

## By UK City

Top 20 UK cities with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| City | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| [London](https://jobsdato.com/jobs/london) | 160 | 144 | 90.0% | £14.25 | £8.40 to £65.00 |
| [Edinburgh](https://jobsdato.com/jobs/edinburgh) | 50 | 25 | 50.0% | £13.21 | £12.71 to £17.00 |
| [Glasgow](https://jobsdato.com/jobs/glasgow) | 42 | 26 | 61.9% | £13.68 | £8.00 to £28.00 |
| [Birmingham](https://jobsdato.com/jobs/birmingham) | 42 | 24 | 57.1% | £13.27 | £12.71 to £36.50 |
| [Manchester](https://jobsdato.com/jobs/manchester) | 42 | 21 | 50.0% | £13.29 | £8.00 to £46.00 |
| [Belfast](https://jobsdato.com/jobs/belfast) | 36 | 27 | 75.0% | £13.52 | £12.21 to £22.35 |
| [Bristol](https://jobsdato.com/jobs/bristol) | 30 | 23 | 76.7% | £13.68 | £12.71 to £21.45 |
| [Leeds](https://jobsdato.com/jobs/leeds) | 25 | 17 | 68.0% | £13.68 | £8.40 to £37.00 |
| Oxford | 24 | 11 | 45.8% | £13.01 | £8.00 to £32.00 |
| [Cambridge](https://jobsdato.com/jobs/cambridge) | 22 | 14 | 63.6% | £13.28 | £12.71 to £39.00 |
| Derby | 20 | 10 | 50.0% | £13.12 | £12.02 to £13.86 |
| [Reading](https://jobsdato.com/jobs/reading) | 19 | 11 | 57.9% | £13.45 | £8.00 to £24.00 |
| Leicester | 17 | 10 | 58.8% | £13.45 | £8.00 to £20.90 |
| Southampton | 13 | 10 | 76.9% | £13.30 | £12.71 to £15.59 |
| Inverness | 12 | 8 | 66.7% | £13.93 | £11.56 to £20.48 |
| Norwich | 11 | 9 | 81.8% | £13.68 | £8.00 to £16.87 |
| Chester | 11 | 8 | 72.7% | £13.45 | £12.71 to £22.50 |
| Milton Keynes | 11 | 7 | 63.6% | £13.68 | £8.40 to £19.00 |
| Poole | 11 | 7 | 63.6% | £13.89 | £13.10 to £19.77 |
| Nottingham | 11 | 5 | 45.5% | £13.18 | £12.71 to £37.50 |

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
Source: RoleFinder UK Hourly Pay vs. April 2027 National Living Wage dataset (https://jobsdato.com/data/uk-hourly-pay-2027), snapshot 2026-12-17, CC BY 4.0.
```

BibTeX:

```bibtex
@dataset{rolefinder_uk_hourly_pay_2027,
  author       = {{RoleFinder (jobsdato.com)}},
  title        = {{UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset}},
  year         = {2026},
  version      = {2026-12-17},
  publisher    = {RoleFinder},
  url          = {https://jobsdato.com/data/uk-hourly-pay-2027},
  license      = {CC-BY-4.0}
}
```
