# UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset

A daily-updated open dataset comparing advertised starting hourly wages in active UK GBP job ads against the **£13.21/hr** National Living Wage (age 21+) taking effect on **1 April 2027** (and **£11.27/hr** for ages 18 to 20). Published by [RoleFinder (jobsdato.com)](https://jobsdato.com/data/uk-hourly-pay-2027) under **CC BY 4.0**.

## Latest Snapshot

- **Snapshot date:** 28 December 2026 (`2026-12-28T16:38:34Z`)
- **Active UK hourly GBP ads counted:** 2,047 across 132 employers
- **Starting at £13.21/hr or more (April 2027 NLW):** **66.5%** (1,362 of 2,047 roles)
- **Top of pay range reaching £13.21/hr+:** 68.6% (1,404 roles)
- **Starting at £11.27/hr+ (April 2027 age 18 to 20 rate):** 98.3% (2,012 roles)
- **Starting hourly pay distribution:** median **£13.68/hr** (25th to 75th percentile: £13.10 to £14.48; min £8.00, max £65.00)
- **Retail and Hospitality gap:** only **31.1%** (121 of 389, median £12.90/hr) currently start at £13.21/hr or above (68.9% start below the April 2027 floor)
- **Sector contrast:** Healthcare is at **64.4%** (87 roles, median £14.38), while Care and Social Work sits at **70.3%** (101 roles) and Customer Support at **37.8%** (98 roles)
- **Major high-volume consumer employers:** Asda (34.5% of 116, median £13.10), B&Q (32.1% of 78, median £13.10), Nando’s (27.4% of 62, median £12.80), Bupa (41.9% of 74, median £13.10), Moto Hospitality (27.3% of 22, median £12.90)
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
| [Royal Mail](https://jobsdato.com/companies/royal-mail) | 386 | 364 | 94.3% | £13.68 | £12.71 to £16.24 |
| [Tesco](https://jobsdato.com/companies/tesco) | 130 | 130 | 100.0% | £14.18 | £13.28 to £15.59 |
| [Asda](https://jobsdato.com/companies/asda) | 116 | 40 | 34.5% | £13.10 | £13.10 to £16.64 |
| [Co-op Group](https://jobsdato.com/companies/co-op-group) | 102 | 70 | 68.6% | £13.47 | £13.04 to £17.39 |
| [Sanctuary Housing Association](https://jobsdato.com/companies/sanctuary-housing-association) | 92 | 67 | 72.8% | £13.38 | £12.71 to £21.97 |
| [DCK Group](https://jobsdato.com/companies/dck-group) | 79 | 2 | 2.5% | £12.71 | £12.71 to £13.71 |
| [B&Q](https://jobsdato.com/companies/b-q) | 78 | 25 | 32.1% | £13.10 | £13.10 to £14.91 |
| [Nuffield Health](https://jobsdato.com/companies/nuffield-health) | 75 | 35 | 46.7% | £13.10 | £12.84 to £35.00 |
| [Bupa](https://jobsdato.com/companies/bupa) | 74 | 31 | 41.9% | £13.10 | £12.75 to £34.00 |
| [Nando’s](https://jobsdato.com/companies/nandos) | 62 | 17 | 27.4% | £12.80 | £8.20 to £14.29 |
| [Circle Health](https://jobsdato.com/companies/circle-health) | 55 | 39 | 70.9% | £20.00 | £12.30 to £50.00 |
| [Serco](https://jobsdato.com/companies/serco) | 45 | 34 | 75.6% | £13.56 | £8.00 to £19.57 |
| [Swissport International AG](https://jobsdato.com/companies/swissport-international-ag) | 37 | 11 | 29.7% | £12.91 | £12.91 to £13.79 |
| [Priory Group](https://jobsdato.com/companies/priory-group) | 35 | 35 | 100.0% | £13.45 | £13.45 to £65.00 |
| [Hilton Worldwide Holdings](https://jobsdato.com/companies/hilton-worldwide-holdings) | 33 | 15 | 45.5% | £13.09 | £12.71 to £20.00 |
| [Stagecoach](https://jobsdato.com/companies/stagecoach) | 31 | 29 | 93.5% | £15.27 | £13.13 to £21.42 |
| [Marriott International](https://jobsdato.com/companies/marriott-international) | 30 | 23 | 76.7% | £14.05 | £12.71 to £18.13 |
| [Bright Horizons](https://jobsdato.com/companies/bright-horizons) | 29 | 27 | 93.1% | £14.36 | £12.75 to £14.98 |
| [G4S](https://jobsdato.com/companies/g4s) | 28 | 16 | 57.1% | £13.45 | £12.71 to £16.00 |
| [SSP Deutschland](https://jobsdato.com/companies/ssp-deutschland) | 27 | 12 | 44.4% | £12.85 | £12.71 to £15.70 |
| [Busy Bees Nurseries](https://jobsdato.com/companies/busy-bees-nurseries) | 25 | 8 | 32.0% | £12.75 | £12.75 to £17.37 |
| [Moto Hospitality](https://jobsdato.com/companies/moto-hospitality) | 22 | 6 | 27.3% | £12.90 | £10.82 to £14.90 |
| [Biffa](https://jobsdato.com/companies/biffa) | 21 | 20 | 95.2% | £16.87 | £12.71 to £22.13 |
| [Vodafone](https://jobsdato.com/companies/vodafone) | 20 | 20 | 100.0% | £13.45 | £13.45 to £14.80 |
| [David Lloyd](https://jobsdato.com/companies/david-lloyd) | 20 | 17 | 85.0% | £13.70 | £13.00 to £45.00 |

## By Role Category

18 role categories with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| Role category | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| Driver | 485 | 460 | 94.8% | £13.68 | £12.71 to £19.46 |
| Retail and Hospitality | 389 | 121 | 31.1% | £12.90 | £8.20 to £26.00 |
| Care and Social Work | 101 | 71 | 70.3% | £13.45 | £8.00 to £48.00 |
| Customer Support | 98 | 37 | 37.8% | £13.10 | £12.71 to £26.00 |
| Cleaning and Housekeeping | 96 | 26 | 27.1% | £12.91 | £10.85 to £17.00 |
| Sales | 90 | 7 | 7.8% | £12.71 | £8.84 to £14.80 |
| Healthcare | 87 | 56 | 64.4% | £14.38 | £12.71 to £65.00 |
| Teaching and Education | 65 | 49 | 75.4% | £14.36 | £8.00 to £50.00 |
| Administrative | 46 | 24 | 52.2% | £13.23 | £8.00 to £15.42 |
| Technician and Trades | 39 | 36 | 92.3% | £17.00 | £8.00 to £24.00 |
| Internship | 37 | 17 | 45.9% | £13.08 | £8.00 to £27.50 |
| Nursing | 36 | 35 | 97.2% | £20.00 | £12.82 to £35.20 |
| Warehouse | 26 | 15 | 57.7% | £13.34 | £12.71 to £17.00 |
| Chef and Cook | 23 | 19 | 82.6% | £14.00 | £12.71 to £26.00 |
| Finance and Accounting | 12 | 10 | 83.3% | £18.77 | £12.02 to £22.50 |
| Manufacturing and Production | 9 | 4 | 44.4% | £13.10 | £12.71 to £17.64 |
| Security Guard | 8 | 5 | 62.5% | £13.45 | £12.71 to £14.26 |
| Accountant | 6 | 6 | 100.0% | £22.50 | £22.50 to £22.50 |

## By UK City

Top 20 UK cities with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| City | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| [London](https://jobsdato.com/jobs/london) | 136 | 112 | 82.4% | £14.25 | £12.71 to £39.04 |
| [Manchester](https://jobsdato.com/jobs/manchester) | 44 | 22 | 50.0% | £13.22 | £8.00 to £46.00 |
| [Edinburgh](https://jobsdato.com/jobs/edinburgh) | 39 | 19 | 48.7% | £13.10 | £12.71 to £17.00 |
| [Birmingham](https://jobsdato.com/jobs/birmingham) | 38 | 18 | 47.4% | £12.91 | £8.20 to £36.50 |
| [Glasgow](https://jobsdato.com/jobs/glasgow) | 29 | 16 | 55.2% | £13.68 | £11.56 to £28.00 |
| [Belfast](https://jobsdato.com/jobs/belfast) | 27 | 21 | 77.8% | £13.55 | £12.71 to £22.35 |
| [Bristol](https://jobsdato.com/jobs/bristol) | 23 | 21 | 91.3% | £13.64 | £12.71 to £41.00 |
| Southampton | 18 | 13 | 72.2% | £13.46 | £12.71 to £15.59 |
| [Leeds](https://jobsdato.com/jobs/leeds) | 18 | 10 | 55.6% | £13.34 | £12.71 to £33.00 |
| Oxford | 18 | 8 | 44.4% | £13.10 | £12.71 to £32.00 |
| [Reading](https://jobsdato.com/jobs/reading) | 15 | 9 | 60.0% | £13.47 | £8.00 to £24.00 |
| Brighton | 13 | 12 | 92.3% | £14.50 | £12.71 to £50.00 |
| Leicester | 12 | 9 | 75.0% | £13.56 | £8.00 to £20.90 |
| Derby | 12 | 5 | 41.7% | £12.96 | £12.02 to £13.86 |
| Chester | 11 | 6 | 54.5% | £13.28 | £12.71 to £21.75 |
| York | 10 | 5 | 50.0% | £13.33 | £12.71 to £14.48 |
| Luton | 10 | 0 | 0.0% | £12.91 | £8.40 to £13.04 |
| Ipswich | 9 | 9 | 100.0% | £13.56 | £13.45 to £16.87 |
| Exeter | 9 | 7 | 77.8% | £13.68 | £12.71 to £25.00 |
| Guildford | 9 | 7 | 77.8% | £13.60 | £13.10 to £25.00 |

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
Source: RoleFinder UK Hourly Pay vs. April 2027 National Living Wage dataset (https://jobsdato.com/data/uk-hourly-pay-2027), snapshot 2026-12-28, CC BY 4.0.
```

BibTeX:

```bibtex
@dataset{rolefinder_uk_hourly_pay_2027,
  author       = {{RoleFinder (jobsdato.com)}},
  title        = {{UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset}},
  year         = {2026},
  version      = {2026-12-28},
  publisher    = {RoleFinder},
  url          = {https://jobsdato.com/data/uk-hourly-pay-2027},
  license      = {CC-BY-4.0}
}
```
