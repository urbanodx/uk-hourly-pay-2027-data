# UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset

A daily-updated open dataset comparing advertised starting hourly wages in active UK GBP job ads against the **£13.21/hr** National Living Wage (age 21+) taking effect on **1 April 2027** (and **£11.27/hr** for ages 18 to 20). Published by [RoleFinder (jobsdato.com)](https://jobsdato.com/data/uk-hourly-pay-2027) under **CC BY 4.0**.

## Latest Snapshot

- **Snapshot date:** 21 December 2026 (`2026-12-21T15:09:12Z`)
- **Active UK hourly GBP ads counted:** 2,521 across 132 employers
- **Starting at £13.21/hr or more (April 2027 NLW):** **65.7%** (1,656 of 2,521 roles)
- **Top of pay range reaching £13.21/hr+:** 67.5% (1,702 roles)
- **Starting at £11.27/hr+ (April 2027 age 18 to 20 rate):** 97.9% (2,468 roles)
- **Starting hourly pay distribution:** median **£13.68/hr** (25th to 75th percentile: £13.10 to £14.48; min £8.00, max £65.00)
- **Retail and Hospitality gap:** only **30.9%** (150 of 485, median £12.90/hr) currently start at £13.21/hr or above (69.1% start below the April 2027 floor)
- **Sector contrast:** Healthcare is at **62.9%** (89 roles, median £13.75), while Care and Social Work sits at **78.9%** (171 roles) and Customer Support at **37.7%** (106 roles)
- **Major high-volume consumer employers:** Asda (31.5% of 143, median £13.10), B&Q (36.1% of 97, median £13.10), Nando’s (27.1% of 70, median £12.71), Bupa (48.8% of 80, median £13.15)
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
| [Royal Mail](https://jobsdato.com/companies/royal-mail) | 431 | 400 | 92.8% | £13.68 | £12.71 to £16.24 |
| [Sanctuary Housing Association](https://jobsdato.com/companies/sanctuary-housing-association) | 265 | 192 | 72.5% | £13.45 | £12.71 to £23.28 |
| [Tesco](https://jobsdato.com/companies/tesco) | 152 | 152 | 100.0% | £13.70 | £13.28 to £15.59 |
| [Asda](https://jobsdato.com/companies/asda) | 143 | 45 | 31.5% | £13.10 | £13.10 to £16.64 |
| [Co-op Group](https://jobsdato.com/companies/co-op-group) | 109 | 75 | 68.8% | £13.47 | £13.04 to £15.73 |
| [B&Q](https://jobsdato.com/companies/b-q) | 97 | 35 | 36.1% | £13.10 | £13.10 to £15.57 |
| [DCK Group](https://jobsdato.com/companies/dck-group) | 95 | 3 | 3.2% | £12.71 | £12.71 to £13.71 |
| [Nuffield Health](https://jobsdato.com/companies/nuffield-health) | 81 | 35 | 43.2% | £13.10 | £12.84 to £35.00 |
| [Bupa](https://jobsdato.com/companies/bupa) | 80 | 39 | 48.8% | £13.15 | £12.75 to £61.25 |
| [Nando’s](https://jobsdato.com/companies/nandos) | 70 | 19 | 27.1% | £12.71 | £8.20 to £14.29 |
| [Priory Group](https://jobsdato.com/companies/priory-group) | 67 | 64 | 95.5% | £13.45 | £12.71 to £65.00 |
| [Circle Health](https://jobsdato.com/companies/circle-health) | 58 | 37 | 63.8% | £18.75 | £12.30 to £50.00 |
| [Hilton Worldwide Holdings](https://jobsdato.com/companies/hilton-worldwide-holdings) | 40 | 18 | 45.0% | £13.02 | £12.71 to £20.00 |
| [Pret A Manger](https://jobsdato.com/companies/pret-a-manger) | 39 | 32 | 82.1% | £13.85 | £12.75 to £15.10 |
| [Swissport International AG](https://jobsdato.com/companies/swissport-international-ag) | 39 | 13 | 33.3% | £12.91 | £12.91 to £15.60 |
| [Busy Bees Nurseries](https://jobsdato.com/companies/busy-bees-nurseries) | 37 | 16 | 43.2% | £12.75 | £12.75 to £17.37 |
| [Stagecoach](https://jobsdato.com/companies/stagecoach) | 36 | 33 | 91.7% | £15.25 | £12.21 to £25.73 |
| [David Lloyd](https://jobsdato.com/companies/david-lloyd) | 33 | 28 | 84.8% | £14.00 | £13.00 to £45.00 |
| [G4S](https://jobsdato.com/companies/g4s) | 31 | 16 | 51.6% | £13.21 | £12.71 to £15.38 |
| [SSP Deutschland](https://jobsdato.com/companies/ssp-deutschland) | 25 | 11 | 44.0% | £12.85 | £12.71 to £15.70 |
| [Marriott International](https://jobsdato.com/companies/marriott-international) | 24 | 16 | 66.7% | £13.52 | £12.71 to £17.42 |
| [Biffa](https://jobsdato.com/companies/biffa) | 23 | 22 | 95.7% | £16.87 | £12.71 to £22.13 |
| [Serco](https://jobsdato.com/companies/serco) | 23 | 10 | 43.5% | £12.75 | £8.00 to £19.57 |
| [Explore Learning](https://jobsdato.com/companies/explore-learning) | 23 | 0 | 0.0% | £8.40 | £8.40 to £8.40 |
| [Bright Horizons](https://jobsdato.com/companies/bright-horizons) | 21 | 14 | 66.7% | £14.15 | £12.75 to £15.00 |

## By Role Category

15 role categories with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| Role category | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| Driver | 549 | 498 | 90.7% | £13.68 | £12.21 to £19.46 |
| Retail and Hospitality | 485 | 150 | 30.9% | £12.90 | £8.00 to £20.00 |
| Care and Social Work | 171 | 135 | 78.9% | £13.45 | £8.00 to £39.50 |
| Cleaning and Housekeeping | 139 | 35 | 25.2% | £12.90 | £10.85 to £17.66 |
| Customer Support | 106 | 40 | 37.7% | £13.10 | £12.71 to £15.54 |
| Sales | 105 | 5 | 4.8% | £12.71 | £8.84 to £15.45 |
| Healthcare | 89 | 56 | 62.9% | £13.75 | £12.71 to £65.00 |
| Teaching and Education | 78 | 42 | 53.8% | £13.60 | £8.00 to £50.00 |
| Administrative | 53 | 24 | 45.3% | £13.10 | £8.00 to £37.50 |
| Nursing | 51 | 49 | 96.1% | £21.00 | £12.82 to £35.20 |
| Technician and Trades | 50 | 46 | 92.0% | £17.50 | £8.00 to £24.00 |
| Internship | 43 | 15 | 34.9% | £12.21 | £8.00 to £16.00 |
| Warehouse | 31 | 18 | 58.1% | £13.29 | £12.71 to £15.55 |
| Finance and Accounting | 12 | 11 | 91.7% | £18.50 | £12.02 to £27.00 |
| Manufacturing and Production | 8 | 3 | 37.5% | £13.10 | £12.21 to £14.65 |

## By UK City

Top 20 UK cities with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| City | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| [London](https://jobsdato.com/jobs/london) | 146 | 124 | 84.9% | £14.25 | £8.40 to £65.00 |
| [Edinburgh](https://jobsdato.com/jobs/edinburgh) | 48 | 21 | 43.8% | £13.10 | £12.71 to £17.00 |
| [Manchester](https://jobsdato.com/jobs/manchester) | 47 | 22 | 46.8% | £13.15 | £8.00 to £46.00 |
| [Birmingham](https://jobsdato.com/jobs/birmingham) | 44 | 25 | 56.8% | £13.27 | £12.71 to £36.50 |
| [Glasgow](https://jobsdato.com/jobs/glasgow) | 42 | 26 | 61.9% | £13.68 | £11.56 to £28.00 |
| [Belfast](https://jobsdato.com/jobs/belfast) | 35 | 27 | 77.1% | £13.57 | £12.21 to £22.35 |
| [Bristol](https://jobsdato.com/jobs/bristol) | 25 | 20 | 80.0% | £13.70 | £12.71 to £41.00 |
| [Leeds](https://jobsdato.com/jobs/leeds) | 25 | 15 | 60.0% | £13.43 | £8.40 to £33.00 |
| Oxford | 24 | 12 | 50.0% | £13.19 | £12.71 to £32.00 |
| [Reading](https://jobsdato.com/jobs/reading) | 19 | 11 | 57.9% | £13.45 | £8.00 to £24.00 |
| Derby | 18 | 9 | 50.0% | £13.12 | £12.02 to £13.86 |
| Southampton | 17 | 13 | 76.5% | £13.45 | £12.71 to £15.59 |
| [Cambridge](https://jobsdato.com/jobs/cambridge) | 16 | 11 | 68.8% | £14.09 | £12.71 to £39.00 |
| Leicester | 16 | 9 | 56.2% | £13.37 | £8.00 to £20.90 |
| Worcester | 14 | 10 | 71.4% | £13.27 | £12.71 to £16.00 |
| Ipswich | 12 | 11 | 91.7% | £13.57 | £13.15 to £17.50 |
| Exeter | 12 | 9 | 75.0% | £13.69 | £12.71 to £25.00 |
| Liverpool | 12 | 6 | 50.0% | £13.21 | £12.71 to £14.84 |
| Poole | 11 | 8 | 72.7% | £14.00 | £13.10 to £19.77 |
| Milton Keynes | 11 | 7 | 63.6% | £13.68 | £8.40 to £19.57 |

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
Source: RoleFinder UK Hourly Pay vs. April 2027 National Living Wage dataset (https://jobsdato.com/data/uk-hourly-pay-2027), snapshot 2026-12-21, CC BY 4.0.
```

BibTeX:

```bibtex
@dataset{rolefinder_uk_hourly_pay_2027,
  author       = {{RoleFinder (jobsdato.com)}},
  title        = {{UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset}},
  year         = {2026},
  version      = {2026-12-21},
  publisher    = {RoleFinder},
  url          = {https://jobsdato.com/data/uk-hourly-pay-2027},
  license      = {CC-BY-4.0}
}
```
