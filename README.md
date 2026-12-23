# UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset

A daily-updated open dataset comparing advertised starting hourly wages in active UK GBP job ads against the **£13.21/hr** National Living Wage (age 21+) taking effect on **1 April 2027** (and **£11.27/hr** for ages 18 to 20). Published by [RoleFinder (jobsdato.com)](https://jobsdato.com/data/uk-hourly-pay-2027) under **CC BY 4.0**.

## Latest Snapshot

- **Snapshot date:** 23 December 2026 (`2026-12-23T13:33:13Z`)
- **Active UK hourly GBP ads counted:** 2,482 across 131 employers
- **Starting at £13.21/hr or more (April 2027 NLW):** **66.4%** (1,649 of 2,482 roles)
- **Top of pay range reaching £13.21/hr+:** 68.4% (1,697 roles)
- **Starting at £11.27/hr+ (April 2027 age 18 to 20 rate):** 98.1% (2,435 roles)
- **Starting hourly pay distribution:** median **£13.68/hr** (25th to 75th percentile: £13.10 to £14.48; min £8.00, max £65.00)
- **Retail and Hospitality gap:** only **30.9%** (149 of 482, median £12.90/hr) currently start at £13.21/hr or above (69.1% start below the April 2027 floor)
- **Sector contrast:** Healthcare is at **60.9%** (92 roles, median £13.72), while Care and Social Work sits at **78.8%** (160 roles) and Customer Support at **37.5%** (104 roles)
- **Major high-volume consumer employers:** Asda (33.3% of 129, median £13.10), B&Q (36.6% of 93, median £13.10), Nando’s (28.9% of 76, median £12.90), Bupa (48.2% of 85, median £13.14), Moto Hospitality (28.6% of 21, median £12.90)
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
| [Royal Mail](https://jobsdato.com/companies/royal-mail) | 440 | 407 | 92.5% | £13.68 | £12.71 to £16.24 |
| [Sanctuary Housing Association](https://jobsdato.com/companies/sanctuary-housing-association) | 269 | 195 | 72.5% | £13.45 | £12.71 to £23.28 |
| [Tesco](https://jobsdato.com/companies/tesco) | 150 | 150 | 100.0% | £13.70 | £13.28 to £15.59 |
| [Asda](https://jobsdato.com/companies/asda) | 129 | 43 | 33.3% | £13.10 | £13.10 to £16.64 |
| [Co-op Group](https://jobsdato.com/companies/co-op-group) | 111 | 73 | 65.8% | £13.47 | £13.04 to £15.22 |
| [B&Q](https://jobsdato.com/companies/b-q) | 93 | 34 | 36.6% | £13.10 | £13.10 to £15.57 |
| [Bupa](https://jobsdato.com/companies/bupa) | 85 | 41 | 48.2% | £13.14 | £12.75 to £61.25 |
| [DCK Group](https://jobsdato.com/companies/dck-group) | 83 | 3 | 3.6% | £12.71 | £12.71 to £13.71 |
| [Nuffield Health](https://jobsdato.com/companies/nuffield-health) | 77 | 36 | 46.8% | £13.10 | £12.84 to £35.00 |
| [Nando’s](https://jobsdato.com/companies/nandos) | 76 | 22 | 28.9% | £12.90 | £8.20 to £14.29 |
| [Circle Health](https://jobsdato.com/companies/circle-health) | 59 | 38 | 64.4% | £19.50 | £12.30 to £50.00 |
| [Priory Group](https://jobsdato.com/companies/priory-group) | 51 | 49 | 96.1% | £13.45 | £12.71 to £65.00 |
| [Stagecoach](https://jobsdato.com/companies/stagecoach) | 40 | 37 | 92.5% | £15.26 | £12.21 to £24.10 |
| [Swissport International AG](https://jobsdato.com/companies/swissport-international-ag) | 39 | 13 | 33.3% | £12.91 | £12.91 to £15.60 |
| [Bright Horizons](https://jobsdato.com/companies/bright-horizons) | 35 | 28 | 80.0% | £13.50 | £12.75 to £14.98 |
| [Hilton Worldwide Holdings](https://jobsdato.com/companies/hilton-worldwide-holdings) | 35 | 15 | 42.9% | £13.09 | £12.71 to £20.00 |
| [G4S](https://jobsdato.com/companies/g4s) | 31 | 17 | 54.8% | £13.41 | £12.71 to £15.38 |
| [Busy Bees Nurseries](https://jobsdato.com/companies/busy-bees-nurseries) | 31 | 12 | 38.7% | £12.75 | £12.75 to £17.37 |
| [Marriott International](https://jobsdato.com/companies/marriott-international) | 29 | 21 | 72.4% | £13.61 | £12.71 to £18.13 |
| [Biffa](https://jobsdato.com/companies/biffa) | 26 | 25 | 96.2% | £16.87 | £12.71 to £22.13 |
| [David Lloyd](https://jobsdato.com/companies/david-lloyd) | 26 | 22 | 84.6% | £14.00 | £13.00 to £45.00 |
| [SSP Deutschland](https://jobsdato.com/companies/ssp-deutschland) | 26 | 11 | 42.3% | £12.85 | £12.71 to £15.70 |
| [Moto Hospitality](https://jobsdato.com/companies/moto-hospitality) | 21 | 6 | 28.6% | £12.90 | £12.83 to £14.90 |
| [Vodafone](https://jobsdato.com/companies/vodafone) | 20 | 20 | 100.0% | £13.72 | £13.45 to £15.85 |
| [Pret A Manger](https://jobsdato.com/companies/pret-a-manger) | 20 | 15 | 75.0% | £13.97 | £12.80 to £15.10 |

## By Role Category

18 role categories with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| Role category | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| Driver | 558 | 519 | 93.0% | £13.68 | £12.21 to £19.46 |
| Retail and Hospitality | 482 | 149 | 30.9% | £12.90 | £8.00 to £20.00 |
| Care and Social Work | 160 | 126 | 78.8% | £13.45 | £8.00 to £39.50 |
| Cleaning and Housekeeping | 145 | 39 | 26.9% | £12.91 | £10.85 to £17.66 |
| Customer Support | 104 | 39 | 37.5% | £13.10 | £12.71 to £15.54 |
| Sales | 97 | 6 | 6.2% | £12.71 | £8.84 to £14.80 |
| Healthcare | 92 | 56 | 60.9% | £13.72 | £12.71 to £65.00 |
| Teaching and Education | 84 | 52 | 61.9% | £13.50 | £8.00 to £50.00 |
| Nursing | 50 | 48 | 96.0% | £21.20 | £12.82 to £35.20 |
| Technician and Trades | 49 | 45 | 91.8% | £17.50 | £8.00 to £24.00 |
| Administrative | 48 | 24 | 50.0% | £13.18 | £8.00 to £17.62 |
| Internship | 40 | 17 | 42.5% | £12.56 | £8.00 to £19.06 |
| Warehouse | 32 | 19 | 59.4% | £13.36 | £12.71 to £17.00 |
| Chef and Cook | 23 | 20 | 87.0% | £13.58 | £12.71 to £20.00 |
| Finance and Accounting | 13 | 11 | 84.6% | £22.50 | £12.02 to £27.00 |
| Security Guard | 11 | 7 | 63.6% | £13.45 | £12.71 to £16.62 |
| Manufacturing and Production | 10 | 4 | 40.0% | £13.10 | £12.21 to £17.64 |
| Accountant | 6 | 6 | 100.0% | £22.50 | £22.50 to £22.50 |

## By UK City

Top 20 UK cities with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| City | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| [London](https://jobsdato.com/jobs/london) | 149 | 123 | 82.6% | £14.04 | £8.40 to £61.25 |
| [Manchester](https://jobsdato.com/jobs/manchester) | 49 | 26 | 53.1% | £13.50 | £8.00 to £46.00 |
| [Birmingham](https://jobsdato.com/jobs/birmingham) | 46 | 26 | 56.5% | £13.27 | £12.71 to £36.50 |
| [Edinburgh](https://jobsdato.com/jobs/edinburgh) | 44 | 21 | 47.7% | £13.10 | £12.71 to £17.00 |
| [Glasgow](https://jobsdato.com/jobs/glasgow) | 37 | 21 | 56.8% | £13.68 | £11.56 to £28.00 |
| [Belfast](https://jobsdato.com/jobs/belfast) | 31 | 25 | 80.6% | £13.57 | £12.21 to £22.35 |
| [Leeds](https://jobsdato.com/jobs/leeds) | 25 | 15 | 60.0% | £13.43 | £8.40 to £33.00 |
| Oxford | 24 | 11 | 45.8% | £13.10 | £12.71 to £32.00 |
| [Bristol](https://jobsdato.com/jobs/bristol) | 22 | 17 | 77.3% | £13.68 | £12.71 to £41.00 |
| Southampton | 19 | 15 | 78.9% | £13.45 | £12.71 to £15.59 |
| [Reading](https://jobsdato.com/jobs/reading) | 18 | 10 | 55.6% | £13.35 | £8.00 to £24.00 |
| Leicester | 17 | 10 | 58.8% | £13.45 | £8.00 to £20.90 |
| Exeter | 16 | 13 | 81.2% | £14.09 | £12.71 to £40.00 |
| Derby | 16 | 7 | 43.8% | £12.96 | £12.02 to £13.86 |
| [Cambridge](https://jobsdato.com/jobs/cambridge) | 14 | 12 | 85.7% | £14.48 | £12.90 to £39.00 |
| Ipswich | 13 | 12 | 92.3% | £13.68 | £13.15 to £17.50 |
| Chester | 12 | 5 | 41.7% | £12.87 | £12.71 to £21.75 |
| Worcester | 11 | 8 | 72.7% | £13.27 | £12.71 to £16.00 |
| Milton Keynes | 11 | 7 | 63.6% | £13.28 | £8.40 to £19.57 |
| [Cardiff](https://jobsdato.com/jobs/cardiff) | 10 | 8 | 80.0% | £13.77 | £12.71 to £39.50 |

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
Source: RoleFinder UK Hourly Pay vs. April 2027 National Living Wage dataset (https://jobsdato.com/data/uk-hourly-pay-2027), snapshot 2026-12-23, CC BY 4.0.
```

BibTeX:

```bibtex
@dataset{rolefinder_uk_hourly_pay_2027,
  author       = {{RoleFinder (jobsdato.com)}},
  title        = {{UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset}},
  year         = {2026},
  version      = {2026-12-23},
  publisher    = {RoleFinder},
  url          = {https://jobsdato.com/data/uk-hourly-pay-2027},
  license      = {CC-BY-4.0}
}
```
