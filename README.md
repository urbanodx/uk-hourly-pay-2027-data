# UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset

A daily-updated open dataset comparing advertised starting hourly wages in active UK GBP job ads against the **£13.21/hr** National Living Wage (age 21+) taking effect on **1 April 2027** (and **£11.27/hr** for ages 18 to 20). Published by [RoleFinder (jobsdato.com)](https://jobsdato.com/data/uk-hourly-pay-2027) under **CC BY 4.0**.

## Latest Snapshot

- **Snapshot date:** 22 December 2026 (`2026-12-22T13:07:27Z`)
- **Active UK hourly GBP ads counted:** 2,498 across 130 employers
- **Starting at £13.21/hr or more (April 2027 NLW):** **66.0%** (1,649 of 2,498 roles)
- **Top of pay range reaching £13.21/hr+:** 67.9% (1,696 roles)
- **Starting at £11.27/hr+ (April 2027 age 18 to 20 rate):** 98.1% (2,451 roles)
- **Starting hourly pay distribution:** median **£13.68/hr** (25th to 75th percentile: £13.10 to £14.48; min £8.00, max £65.00)
- **Retail and Hospitality gap:** only **31.0%** (153 of 493, median £12.90/hr) currently start at £13.21/hr or above (69.0% start below the April 2027 floor)
- **Sector contrast:** Healthcare is at **61.5%** (91 roles, median £13.75), while Care and Social Work sits at **78.0%** (159 roles) and Customer Support at **37.1%** (105 roles)
- **Major high-volume consumer employers:** Asda (33.6% of 131, median £13.10), B&Q (36.8% of 95, median £13.10), Nando’s (27.0% of 74, median £12.90), Bupa (49.4% of 83, median £13.20)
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
| [Sanctuary Housing Association](https://jobsdato.com/companies/sanctuary-housing-association) | 261 | 189 | 72.4% | £13.45 | £12.71 to £23.28 |
| [Tesco](https://jobsdato.com/companies/tesco) | 144 | 144 | 100.0% | £14.18 | £13.28 to £15.59 |
| [Asda](https://jobsdato.com/companies/asda) | 131 | 44 | 33.6% | £13.10 | £13.10 to £16.64 |
| [Co-op Group](https://jobsdato.com/companies/co-op-group) | 121 | 75 | 62.0% | £13.47 | £13.04 to £15.73 |
| [B&Q](https://jobsdato.com/companies/b-q) | 95 | 35 | 36.8% | £13.10 | £13.10 to £15.57 |
| [Bupa](https://jobsdato.com/companies/bupa) | 83 | 41 | 49.4% | £13.20 | £12.75 to £61.25 |
| [DCK Group](https://jobsdato.com/companies/dck-group) | 83 | 3 | 3.6% | £12.71 | £12.71 to £13.71 |
| [Nuffield Health](https://jobsdato.com/companies/nuffield-health) | 80 | 36 | 45.0% | £13.10 | £12.84 to £35.00 |
| [Nando’s](https://jobsdato.com/companies/nandos) | 74 | 20 | 27.0% | £12.90 | £8.20 to £14.29 |
| [Priory Group](https://jobsdato.com/companies/priory-group) | 60 | 57 | 95.0% | £13.45 | £12.71 to £65.00 |
| [Circle Health](https://jobsdato.com/companies/circle-health) | 60 | 38 | 63.3% | £18.75 | £12.30 to £50.00 |
| [Bright Horizons](https://jobsdato.com/companies/bright-horizons) | 39 | 28 | 71.8% | £13.50 | £12.75 to £15.00 |
| [Swissport International AG](https://jobsdato.com/companies/swissport-international-ag) | 39 | 13 | 33.3% | £12.91 | £12.91 to £15.60 |
| [Busy Bees Nurseries](https://jobsdato.com/companies/busy-bees-nurseries) | 36 | 16 | 44.4% | £12.75 | £12.75 to £17.37 |
| [Stagecoach](https://jobsdato.com/companies/stagecoach) | 35 | 31 | 88.6% | £15.25 | £12.21 to £24.10 |
| [Hilton Worldwide Holdings](https://jobsdato.com/companies/hilton-worldwide-holdings) | 35 | 16 | 45.7% | £13.13 | £12.71 to £20.00 |
| [David Lloyd](https://jobsdato.com/companies/david-lloyd) | 30 | 26 | 86.7% | £13.70 | £13.00 to £45.00 |
| [Pret A Manger](https://jobsdato.com/companies/pret-a-manger) | 30 | 25 | 83.3% | £14.10 | £12.80 to £15.10 |
| [G4S](https://jobsdato.com/companies/g4s) | 28 | 13 | 46.4% | £12.94 | £12.71 to £15.38 |
| [Marriott International](https://jobsdato.com/companies/marriott-international) | 26 | 18 | 69.2% | £13.73 | £12.71 to £17.42 |
| [SSP Deutschland](https://jobsdato.com/companies/ssp-deutschland) | 26 | 11 | 42.3% | £12.85 | £12.71 to £15.70 |
| [Biffa](https://jobsdato.com/companies/biffa) | 24 | 23 | 95.8% | £16.87 | £12.71 to £22.13 |
| [Serco](https://jobsdato.com/companies/serco) | 21 | 10 | 47.6% | £13.20 | £8.00 to £19.57 |
| [Vodafone](https://jobsdato.com/companies/vodafone) | 20 | 20 | 100.0% | £13.72 | £13.45 to £15.85 |

## By Role Category

18 role categories with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| Role category | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| Driver | 548 | 509 | 92.9% | £13.68 | £12.21 to £19.46 |
| Retail and Hospitality | 493 | 153 | 31.0% | £12.90 | £8.00 to £20.00 |
| Care and Social Work | 159 | 124 | 78.0% | £13.45 | £8.00 to £39.50 |
| Cleaning and Housekeeping | 144 | 39 | 27.1% | £12.91 | £10.85 to £17.66 |
| Customer Support | 105 | 39 | 37.1% | £13.10 | £12.71 to £15.54 |
| Sales | 95 | 6 | 6.3% | £12.71 | £8.84 to £15.45 |
| Healthcare | 91 | 56 | 61.5% | £13.75 | £12.71 to £65.00 |
| Teaching and Education | 90 | 54 | 60.0% | £13.50 | £8.00 to £50.00 |
| Nursing | 50 | 48 | 96.0% | £20.93 | £12.82 to £35.20 |
| Technician and Trades | 49 | 45 | 91.8% | £17.50 | £8.00 to £24.00 |
| Administrative | 48 | 23 | 47.9% | £13.10 | £8.00 to £17.62 |
| Internship | 39 | 14 | 35.9% | £12.21 | £8.00 to £16.49 |
| Warehouse | 27 | 15 | 55.6% | £13.25 | £12.71 to £15.55 |
| Chef and Cook | 24 | 21 | 87.5% | £13.70 | £12.71 to £20.00 |
| Finance and Accounting | 12 | 10 | 83.3% | £18.77 | £12.02 to £27.00 |
| Security Guard | 12 | 7 | 58.3% | £13.45 | £12.71 to £16.62 |
| Manufacturing and Production | 9 | 4 | 44.4% | £13.10 | £12.21 to £17.64 |
| Accountant | 5 | 5 | 100.0% | £22.50 | £22.50 to £22.50 |

## By UK City

Top 20 UK cities with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| City | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| [London](https://jobsdato.com/jobs/london) | 151 | 128 | 84.8% | £14.25 | £8.40 to £65.00 |
| [Edinburgh](https://jobsdato.com/jobs/edinburgh) | 46 | 20 | 43.5% | £13.10 | £12.71 to £17.00 |
| [Birmingham](https://jobsdato.com/jobs/birmingham) | 44 | 25 | 56.8% | £13.27 | £12.71 to £36.50 |
| [Manchester](https://jobsdato.com/jobs/manchester) | 44 | 22 | 50.0% | £13.34 | £8.00 to £46.00 |
| [Glasgow](https://jobsdato.com/jobs/glasgow) | 36 | 22 | 61.1% | £13.68 | £11.56 to £28.00 |
| [Belfast](https://jobsdato.com/jobs/belfast) | 32 | 25 | 78.1% | £13.57 | £12.21 to £22.35 |
| [Bristol](https://jobsdato.com/jobs/bristol) | 25 | 19 | 76.0% | £13.68 | £12.71 to £41.00 |
| Oxford | 25 | 12 | 48.0% | £13.10 | £12.71 to £32.00 |
| [Leeds](https://jobsdato.com/jobs/leeds) | 24 | 14 | 58.3% | £13.36 | £8.40 to £33.00 |
| Southampton | 20 | 16 | 80.0% | £13.46 | £12.71 to £15.59 |
| [Reading](https://jobsdato.com/jobs/reading) | 19 | 11 | 57.9% | £13.45 | £8.00 to £24.00 |
| Derby | 17 | 8 | 47.1% | £13.02 | £12.02 to £13.86 |
| Leicester | 16 | 9 | 56.2% | £13.37 | £8.00 to £20.90 |
| [Cambridge](https://jobsdato.com/jobs/cambridge) | 14 | 11 | 78.6% | £14.48 | £12.71 to £39.00 |
| Exeter | 14 | 11 | 78.6% | £13.79 | £12.71 to £25.00 |
| Ipswich | 12 | 11 | 91.7% | £13.57 | £13.15 to £17.50 |
| Worcester | 12 | 9 | 75.0% | £13.27 | £12.71 to £16.00 |
| Poole | 11 | 8 | 72.7% | £14.00 | £13.10 to £19.77 |
| Milton Keynes | 11 | 7 | 63.6% | £13.68 | £8.40 to £19.57 |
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
Source: RoleFinder UK Hourly Pay vs. April 2027 National Living Wage dataset (https://jobsdato.com/data/uk-hourly-pay-2027), snapshot 2026-12-22, CC BY 4.0.
```

BibTeX:

```bibtex
@dataset{rolefinder_uk_hourly_pay_2027,
  author       = {{RoleFinder (jobsdato.com)}},
  title        = {{UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset}},
  year         = {2026},
  version      = {2026-12-22},
  publisher    = {RoleFinder},
  url          = {https://jobsdato.com/data/uk-hourly-pay-2027},
  license      = {CC-BY-4.0}
}
```
