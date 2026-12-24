# UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset

A daily-updated open dataset comparing advertised starting hourly wages in active UK GBP job ads against the **£13.21/hr** National Living Wage (age 21+) taking effect on **1 April 2027** (and **£11.27/hr** for ages 18 to 20). Published by [RoleFinder (jobsdato.com)](https://jobsdato.com/data/uk-hourly-pay-2027) under **CC BY 4.0**.

## Latest Snapshot

- **Snapshot date:** 24 December 2026 (`2026-12-24T14:21:22Z`)
- **Active UK hourly GBP ads counted:** 2,467 across 133 employers
- **Starting at £13.21/hr or more (April 2027 NLW):** **66.7%** (1,646 of 2,467 roles)
- **Top of pay range reaching £13.21/hr+:** 68.6% (1,693 roles)
- **Starting at £11.27/hr+ (April 2027 age 18 to 20 rate):** 98.1% (2,421 roles)
- **Starting hourly pay distribution:** median **£13.68/hr** (25th to 75th percentile: £13.10 to £14.48; min £8.00, max £65.00)
- **Retail and Hospitality gap:** only **31.8%** (156 of 490, median £12.90/hr) currently start at £13.21/hr or above (68.2% start below the April 2027 floor)
- **Sector contrast:** Healthcare is at **63.7%** (91 roles, median £14.00), while Care and Social Work sits at **77.9%** (154 roles) and Customer Support at **37.6%** (101 roles)
- **Major high-volume consumer employers:** Asda (36.2% of 127, median £13.10), B&Q (38.2% of 89, median £13.10), Nando’s (26.9% of 78, median £12.80), Bupa (45.7% of 81, median £13.10), Moto Hospitality (26.1% of 23, median £12.90)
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
| [Royal Mail](https://jobsdato.com/companies/royal-mail) | 454 | 421 | 92.7% | £13.68 | £12.71 to £16.24 |
| [Sanctuary Housing Association](https://jobsdato.com/companies/sanctuary-housing-association) | 267 | 194 | 72.7% | £13.45 | £12.71 to £23.28 |
| [Tesco](https://jobsdato.com/companies/tesco) | 162 | 162 | 100.0% | £13.70 | £13.28 to £15.59 |
| [Asda](https://jobsdato.com/companies/asda) | 127 | 46 | 36.2% | £13.10 | £13.10 to £16.64 |
| [Co-op Group](https://jobsdato.com/companies/co-op-group) | 92 | 62 | 67.4% | £13.47 | £13.04 to £15.22 |
| [B&Q](https://jobsdato.com/companies/b-q) | 89 | 34 | 38.2% | £13.10 | £13.10 to £15.57 |
| [DCK Group](https://jobsdato.com/companies/dck-group) | 87 | 3 | 3.4% | £12.71 | £12.71 to £13.71 |
| [Bupa](https://jobsdato.com/companies/bupa) | 81 | 37 | 45.7% | £13.10 | £12.75 to £61.25 |
| [Nuffield Health](https://jobsdato.com/companies/nuffield-health) | 80 | 40 | 50.0% | £13.16 | £12.84 to £35.00 |
| [Nando’s](https://jobsdato.com/companies/nandos) | 78 | 21 | 26.9% | £12.80 | £8.20 to £14.29 |
| [Circle Health](https://jobsdato.com/companies/circle-health) | 59 | 40 | 67.8% | £20.00 | £12.30 to £50.00 |
| [Priory Group](https://jobsdato.com/companies/priory-group) | 47 | 45 | 95.7% | £13.45 | £12.71 to £65.00 |
| [Bright Horizons](https://jobsdato.com/companies/bright-horizons) | 40 | 34 | 85.0% | £14.15 | £12.75 to £14.98 |
| [Swissport International AG](https://jobsdato.com/companies/swissport-international-ag) | 39 | 13 | 33.3% | £12.91 | £12.91 to £15.60 |
| [Stagecoach](https://jobsdato.com/companies/stagecoach) | 37 | 35 | 94.6% | £16.00 | £13.13 to £24.10 |
| [Hilton Worldwide Holdings](https://jobsdato.com/companies/hilton-worldwide-holdings) | 35 | 15 | 42.9% | £13.09 | £12.71 to £20.00 |
| [Marriott International](https://jobsdato.com/companies/marriott-international) | 31 | 22 | 71.0% | £13.61 | £12.71 to £18.13 |
| [G4S](https://jobsdato.com/companies/g4s) | 31 | 17 | 54.8% | £13.41 | £12.71 to £15.38 |
| [Busy Bees Nurseries](https://jobsdato.com/companies/busy-bees-nurseries) | 30 | 11 | 36.7% | £12.75 | £12.75 to £17.37 |
| [SSP Deutschland](https://jobsdato.com/companies/ssp-deutschland) | 26 | 11 | 42.3% | £12.85 | £12.71 to £15.70 |
| [Biffa](https://jobsdato.com/companies/biffa) | 25 | 24 | 96.0% | £16.87 | £12.71 to £22.13 |
| [David Lloyd](https://jobsdato.com/companies/david-lloyd) | 25 | 21 | 84.0% | £14.00 | £13.00 to £45.00 |
| [Vodafone](https://jobsdato.com/companies/vodafone) | 23 | 23 | 100.0% | £13.72 | £13.45 to £15.85 |
| [Moto Hospitality](https://jobsdato.com/companies/moto-hospitality) | 23 | 6 | 26.1% | £12.90 | £10.82 to £14.90 |
| [Pret A Manger](https://jobsdato.com/companies/pret-a-manger) | 21 | 16 | 76.2% | £13.30 | £12.80 to £15.10 |

## By Role Category

19 role categories with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| Role category | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| Driver | 565 | 528 | 93.5% | £13.68 | £12.71 to £19.46 |
| Retail and Hospitality | 490 | 156 | 31.8% | £12.90 | £8.00 to £26.00 |
| Care and Social Work | 154 | 120 | 77.9% | £13.45 | £8.00 to £39.04 |
| Cleaning and Housekeeping | 139 | 37 | 26.6% | £12.91 | £10.85 to £17.00 |
| Customer Support | 101 | 38 | 37.6% | £13.10 | £12.71 to £26.00 |
| Sales | 99 | 6 | 6.1% | £12.71 | £8.84 to £14.80 |
| Healthcare | 91 | 58 | 63.7% | £14.00 | £12.71 to £65.00 |
| Teaching and Education | 86 | 58 | 67.4% | £14.15 | £8.00 to £50.00 |
| Nursing | 51 | 50 | 98.0% | £21.30 | £12.82 to £35.20 |
| Administrative | 49 | 25 | 51.0% | £13.21 | £8.00 to £17.62 |
| Technician and Trades | 47 | 43 | 91.5% | £17.32 | £8.00 to £24.00 |
| Internship | 38 | 16 | 42.1% | £11.29 | £8.00 to £19.06 |
| Warehouse | 27 | 16 | 59.3% | £13.29 | £12.71 to £17.00 |
| Chef and Cook | 24 | 20 | 83.3% | £13.49 | £12.71 to £26.00 |
| Finance and Accounting | 12 | 10 | 83.3% | £18.77 | £12.02 to £22.50 |
| Security Guard | 10 | 6 | 60.0% | £13.45 | £12.71 to £16.62 |
| Manufacturing and Production | 9 | 4 | 44.4% | £13.10 | £12.71 to £17.64 |
| Accountant | 6 | 6 | 100.0% | £22.50 | £22.50 to £22.50 |
| Research and Science | 5 | 3 | 60.0% | £13.21 | £9.68 to £28.00 |

## By UK City

Top 20 UK cities with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| City | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| [London](https://jobsdato.com/jobs/london) | 158 | 128 | 81.0% | £14.24 | £8.40 to £61.25 |
| [Birmingham](https://jobsdato.com/jobs/birmingham) | 49 | 28 | 57.1% | £13.27 | £8.20 to £36.50 |
| [Manchester](https://jobsdato.com/jobs/manchester) | 47 | 24 | 51.1% | £13.25 | £8.00 to £46.00 |
| [Edinburgh](https://jobsdato.com/jobs/edinburgh) | 44 | 22 | 50.0% | £13.27 | £12.71 to £17.00 |
| [Glasgow](https://jobsdato.com/jobs/glasgow) | 37 | 22 | 59.5% | £13.68 | £11.56 to £28.00 |
| [Belfast](https://jobsdato.com/jobs/belfast) | 29 | 25 | 86.2% | £13.57 | £12.71 to £22.35 |
| [Leeds](https://jobsdato.com/jobs/leeds) | 24 | 14 | 58.3% | £13.36 | £8.40 to £33.00 |
| Oxford | 24 | 11 | 45.8% | £13.10 | £12.71 to £32.00 |
| Southampton | 21 | 15 | 71.4% | £13.45 | £12.71 to £15.59 |
| [Bristol](https://jobsdato.com/jobs/bristol) | 19 | 17 | 89.5% | £14.18 | £12.71 to £41.00 |
| Exeter | 16 | 13 | 81.2% | £14.09 | £12.71 to £40.00 |
| [Reading](https://jobsdato.com/jobs/reading) | 16 | 9 | 56.2% | £13.35 | £8.00 to £24.00 |
| Leicester | 15 | 8 | 53.3% | £13.29 | £8.00 to £20.90 |
| Derby | 14 | 6 | 42.9% | £12.96 | £12.02 to £13.86 |
| Ipswich | 13 | 12 | 92.3% | £13.68 | £13.15 to £17.50 |
| [Cambridge](https://jobsdato.com/jobs/cambridge) | 12 | 10 | 83.3% | £13.69 | £12.90 to £39.00 |
| Liverpool | 12 | 7 | 58.3% | £13.27 | £12.71 to £14.18 |
| Chester | 12 | 5 | 41.7% | £12.87 | £12.71 to £21.75 |
| Milton Keynes | 11 | 7 | 63.6% | £13.28 | £8.40 to £19.57 |
| Inverness | 10 | 8 | 80.0% | £14.54 | £11.56 to £20.48 |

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
Source: RoleFinder UK Hourly Pay vs. April 2027 National Living Wage dataset (https://jobsdato.com/data/uk-hourly-pay-2027), snapshot 2026-12-24, CC BY 4.0.
```

BibTeX:

```bibtex
@dataset{rolefinder_uk_hourly_pay_2027,
  author       = {{RoleFinder (jobsdato.com)}},
  title        = {{UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset}},
  year         = {2026},
  version      = {2026-12-24},
  publisher    = {RoleFinder},
  url          = {https://jobsdato.com/data/uk-hourly-pay-2027},
  license      = {CC-BY-4.0}
}
```
