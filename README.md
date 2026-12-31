# UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset

A daily-updated open dataset comparing advertised starting hourly wages in active UK GBP job ads against the **£13.21/hr** National Living Wage (age 21+) taking effect on **1 April 2027** (and **£11.27/hr** for ages 18 to 20). Published by [RoleFinder (jobsdato.com)](https://jobsdato.com/data/uk-hourly-pay-2027) under **CC BY 4.0**.

## Latest Snapshot

- **Snapshot date:** 31 December 2026 (`2026-12-31T15:03:48Z`)
- **Active UK hourly GBP ads counted:** 2,017 across 125 employers
- **Starting at £13.21/hr or more (April 2027 NLW):** **70.7%** (1,426 of 2,017 roles)
- **Top of pay range reaching £13.21/hr+:** 72.4% (1,461 roles)
- **Starting at £11.27/hr+ (April 2027 age 18 to 20 rate):** 98.7% (1,990 roles)
- **Starting hourly pay distribution:** median **£13.68/hr** (25th to 75th percentile: £13.10 to £14.48; min £8.00, max £65.00)
- **Retail and Hospitality gap:** only **34.5%** (138 of 400, median £13.04/hr) currently start at £13.21/hr or above (65.5% start below the April 2027 floor)
- **Sector contrast:** Healthcare is at **66.7%** (75 roles, median £14.10), while Care and Social Work sits at **70.9%** (110 roles) and Customer Support at **71.4%** (35 roles)
- **Major high-volume consumer employers:** Asda (36.2% of 94, median £13.10), Nando’s (32.8% of 64, median £12.90), Bupa (42.7% of 75, median £13.10), Moto Hospitality (33.3% of 24, median £12.90)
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
| [Royal Mail](https://jobsdato.com/companies/royal-mail) | 355 | 335 | 94.4% | £13.68 | £12.71 to £16.24 |
| [Tesco](https://jobsdato.com/companies/tesco) | 234 | 234 | 100.0% | £13.70 | £13.28 to £15.59 |
| [Co-op Group](https://jobsdato.com/companies/co-op-group) | 114 | 75 | 65.8% | £13.47 | £13.04 to £15.22 |
| [Asda](https://jobsdato.com/companies/asda) | 94 | 34 | 36.2% | £13.10 | £13.10 to £15.64 |
| [Sanctuary Housing Association](https://jobsdato.com/companies/sanctuary-housing-association) | 89 | 68 | 76.4% | £13.54 | £12.71 to £21.97 |
| [Bupa](https://jobsdato.com/companies/bupa) | 75 | 32 | 42.7% | £13.10 | £12.75 to £32.00 |
| [DCK Group](https://jobsdato.com/companies/dck-group) | 72 | 2 | 2.8% | £12.71 | £12.71 to £13.71 |
| [Nando’s](https://jobsdato.com/companies/nandos) | 64 | 21 | 32.8% | £12.90 | £8.20 to £14.29 |
| [Nuffield Health](https://jobsdato.com/companies/nuffield-health) | 63 | 30 | 47.6% | £13.10 | £12.84 to £35.00 |
| [Bright Horizons](https://jobsdato.com/companies/bright-horizons) | 53 | 51 | 96.2% | £14.24 | £12.94 to £15.00 |
| [Circle Health](https://jobsdato.com/companies/circle-health) | 46 | 32 | 69.6% | £20.00 | £12.71 to £50.00 |
| [Serco](https://jobsdato.com/companies/serco) | 41 | 34 | 82.9% | £13.56 | £8.00 to £19.57 |
| [EMED Group](https://jobsdato.com/companies/emed-group) | 39 | 19 | 48.7% | £12.96 | £12.71 to £14.65 |
| [Stagecoach](https://jobsdato.com/companies/stagecoach) | 35 | 33 | 94.3% | £15.27 | £13.13 to £20.48 |
| [The Gym](https://jobsdato.com/companies/the-gym) | 34 | 0 | 0.0% | £12.71 | £12.71 to £12.75 |
| [Priory Group](https://jobsdato.com/companies/priory-group) | 28 | 28 | 100.0% | £13.45 | £13.45 to £65.00 |
| [Currys plc](https://jobsdato.com/companies/currys-plc) | 27 | 6 | 22.2% | £12.71 | £12.71 to £13.86 |
| [David Lloyd](https://jobsdato.com/companies/david-lloyd) | 25 | 22 | 88.0% | £14.16 | £13.00 to £45.00 |
| [Pret A Manger](https://jobsdato.com/companies/pret-a-manger) | 25 | 19 | 76.0% | £13.85 | £12.80 to £14.55 |
| [Hilton Worldwide Holdings](https://jobsdato.com/companies/hilton-worldwide-holdings) | 25 | 10 | 40.0% | £12.95 | £12.71 to £20.00 |
| [Moto Hospitality](https://jobsdato.com/companies/moto-hospitality) | 24 | 8 | 33.3% | £12.90 | £10.82 to £14.90 |
| [Biffa](https://jobsdato.com/companies/biffa) | 23 | 22 | 95.7% | £16.87 | £12.71 to £22.13 |
| [G4S](https://jobsdato.com/companies/g4s) | 23 | 21 | 91.3% | £14.26 | £12.71 to £16.00 |
| [SSP Deutschland](https://jobsdato.com/companies/ssp-deutschland) | 23 | 13 | 56.5% | £13.35 | £12.71 to £15.70 |
| [Marriott International](https://jobsdato.com/companies/marriott-international) | 21 | 17 | 81.0% | £14.25 | £12.75 to £18.13 |

## By Role Category

20 role categories with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| Role category | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| Part-Time | 778 | 519 | 66.7% | £13.68 | £8.00 to £50.00 |
| Driver | 470 | 440 | 93.6% | £13.68 | £12.71 to £19.87 |
| Retail and Hospitality | 400 | 138 | 34.5% | £13.04 | £8.20 to £37.00 |
| Sales | 116 | 15 | 12.9% | £12.71 | £8.84 to £14.10 |
| Care and Social Work | 110 | 78 | 70.9% | £13.45 | £8.00 to £48.00 |
| Cleaning and Housekeeping | 78 | 30 | 38.5% | £13.07 | £10.85 to £37.00 |
| Healthcare | 75 | 50 | 66.7% | £14.10 | £12.71 to £65.00 |
| Teaching and Education | 74 | 63 | 85.1% | £14.36 | £8.00 to £50.00 |
| Administrative | 47 | 22 | 46.8% | £13.10 | £8.00 to £15.05 |
| Customer Support | 35 | 25 | 71.4% | £13.50 | £12.71 to £26.00 |
| Nursing | 30 | 29 | 96.7% | £21.35 | £12.82 to £30.00 |
| Warehouse | 30 | 22 | 73.3% | £14.15 | £12.71 to £27.00 |
| Internship | 30 | 17 | 56.7% | £13.60 | £8.00 to £27.50 |
| Technician and Trades | 25 | 22 | 88.0% | £17.50 | £8.00 to £26.00 |
| Chef and Cook | 20 | 18 | 90.0% | £13.54 | £12.71 to £26.00 |
| Security Guard | 12 | 10 | 83.3% | £13.45 | £12.71 to £14.26 |
| Finance and Accounting | 10 | 9 | 90.0% | £14.23 | £13.09 to £22.50 |
| Manufacturing and Production | 7 | 2 | 28.6% | £13.10 | £12.71 to £17.64 |
| Account Executive | 6 | 6 | 100.0% | £13.86 | £13.86 to £13.86 |
| Physical Therapist | 6 | 6 | 100.0% | £24.00 | £20.00 to £25.10 |

## By UK City

Top 20 UK cities with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| City | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| [London](https://jobsdato.com/jobs/london) | 138 | 116 | 84.1% | £14.29 | £12.71 to £39.04 |
| [Manchester](https://jobsdato.com/jobs/manchester) | 33 | 24 | 72.7% | £13.68 | £12.71 to £46.00 |
| [Glasgow](https://jobsdato.com/jobs/glasgow) | 31 | 15 | 48.4% | £13.19 | £11.56 to £28.00 |
| [Birmingham](https://jobsdato.com/jobs/birmingham) | 29 | 14 | 48.3% | £12.91 | £8.20 to £36.50 |
| [Belfast](https://jobsdato.com/jobs/belfast) | 25 | 19 | 76.0% | £13.68 | £11.56 to £22.35 |
| [Edinburgh](https://jobsdato.com/jobs/edinburgh) | 24 | 16 | 66.7% | £13.68 | £12.71 to £37.00 |
| [Bristol](https://jobsdato.com/jobs/bristol) | 23 | 21 | 91.3% | £14.10 | £12.71 to £41.00 |
| [Leeds](https://jobsdato.com/jobs/leeds) | 19 | 11 | 57.9% | £13.43 | £12.71 to £33.00 |
| Exeter | 16 | 13 | 81.2% | £13.89 | £12.71 to £25.00 |
| Southampton | 16 | 12 | 75.0% | £13.46 | £12.71 to £15.59 |
| Oxford | 14 | 10 | 71.4% | £14.03 | £12.71 to £32.00 |
| [Cardiff](https://jobsdato.com/jobs/cardiff) | 14 | 9 | 64.3% | £13.36 | £12.71 to £17.14 |
| [Reading](https://jobsdato.com/jobs/reading) | 14 | 9 | 64.3% | £13.93 | £12.71 to £25.00 |
| Brighton | 13 | 10 | 76.9% | £13.56 | £12.71 to £50.00 |
| Guildford | 13 | 8 | 61.5% | £13.56 | £12.71 to £25.00 |
| Leicester | 11 | 9 | 81.8% | £14.44 | £8.00 to £20.90 |
| Chester | 11 | 7 | 63.6% | £13.35 | £12.71 to £21.75 |
| Bedford | 10 | 8 | 80.0% | £14.54 | £12.71 to £24.00 |
| Bournemouth | 10 | 8 | 80.0% | £13.81 | £12.72 to £26.00 |
| Nottingham | 10 | 7 | 70.0% | £13.62 | £12.71 to £16.87 |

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
Source: RoleFinder UK Hourly Pay vs. April 2027 National Living Wage dataset (https://jobsdato.com/data/uk-hourly-pay-2027), snapshot 2026-12-31, CC BY 4.0.
```

BibTeX:

```bibtex
@dataset{rolefinder_uk_hourly_pay_2027,
  author       = {{RoleFinder (jobsdato.com)}},
  title        = {{UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset}},
  year         = {2026},
  version      = {2026-12-31},
  publisher    = {RoleFinder},
  url          = {https://jobsdato.com/data/uk-hourly-pay-2027},
  license      = {CC-BY-4.0}
}
```
