# UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset

A daily-updated open dataset comparing advertised starting hourly wages in active UK GBP job ads against the **£13.21/hr** National Living Wage (age 21+) taking effect on **1 April 2027** (and **£11.27/hr** for ages 18 to 20). Published by [RoleFinder (jobsdato.com)](https://jobsdato.com/data/uk-hourly-pay-2027) under **CC BY 4.0**.

## Latest Snapshot

- **Snapshot date:** 6 December 2026 (`2026-12-06T13:20:45Z`)
- **Active UK hourly GBP ads counted:** 1,643 across 91 employers
- **Starting at £13.21/hr or more (April 2027 NLW):** **61.5%** (1,010 of 1,643 roles)
- **Top of pay range reaching £13.21/hr+:** 65.1% (1,070 roles)
- **Starting at £11.27/hr+ (April 2027 age 18 to 20 rate):** 96.9% (1,592 roles)
- **Starting hourly pay distribution:** median **£14.00/hr** (25th to 75th percentile: £13.00 to £24.00; min £5.00, max £195.00)
- **Retail and Hospitality gap:** only **30.1%** (68 of 226, median £13.00/hr) currently start at £13.21/hr or above (69.9% start below the April 2027 floor)
- **Sector contrast:** Healthcare is at **92.3%** (418 roles, median £26.50), while Care and Social Work sits at **34.2%** (76 roles) and Customer Support at **27.5%** (131 roles)
- **Major high-volume consumer employers:** Asda (36.0% of 186, median £13.10), B&Q (32.5% of 123, median £13.10), Nando’s (17.5% of 97, median £13.00), Bupa (47.6% of 84, median £13.10), Moto Hospitality (12.1% of 33, median £13.00)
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
| [Pulse Healthcare](https://jobsdato.com/companies/pulse-healthcare) | 477 | 464 | 97.3% | £27.00 | £5.00 to £195.00 |
| [Asda](https://jobsdato.com/companies/asda) | 186 | 67 | 36.0% | £13.10 | £13.00 to £17.17 |
| [B&Q](https://jobsdato.com/companies/b-q) | 123 | 40 | 32.5% | £13.10 | £13.00 to £15.00 |
| [Nando’s](https://jobsdato.com/companies/nandos) | 97 | 17 | 17.5% | £13.00 | £12.71 to £14.00 |
| [Bupa](https://jobsdato.com/companies/bupa) | 84 | 40 | 47.6% | £13.10 | £12.00 to £32.00 |
| [Nuffield Health](https://jobsdato.com/companies/nuffield-health) | 46 | 8 | 17.4% | £13.00 | £12.84 to £32.00 |
| [Swissport International AG](https://jobsdato.com/companies/swissport-international-ag) | 36 | 19 | 52.8% | £13.35 | £12.91 to £15.60 |
| [Stagecoach](https://jobsdato.com/companies/stagecoach) | 33 | 29 | 87.9% | £15.00 | £13.00 to £24.10 |
| [Moto Hospitality](https://jobsdato.com/companies/moto-hospitality) | 33 | 4 | 12.1% | £13.00 | £12.90 to £14.90 |
| [Travelex](https://jobsdato.com/companies/travelex) | 30 | 30 | 100.0% | £14.00 | £13.50 to £14.00 |
| [Liquid Personnel](https://jobsdato.com/companies/liquid-personnel) | 29 | 29 | 100.0% | £35.00 | £14.00 to £46.00 |
| [LMP Group](https://jobsdato.com/companies/lmp-group) | 23 | 1 | 4.3% | £8.00 | £8.00 to £14.00 |
| [FedEx](https://jobsdato.com/companies/fedex-32798a) | 22 | 22 | 100.0% | £15.00 | £13.29 to £22.00 |
| [David Lloyd](https://jobsdato.com/companies/david-lloyd) | 21 | 15 | 71.4% | £13.30 | £13.00 to £28.00 |
| [Bright Horizons](https://jobsdato.com/companies/bright-horizons-01c0b1) | 21 | 11 | 52.4% | £13.50 | £12.00 to £15.00 |
| [Explore Learning](https://jobsdato.com/companies/explore-learning) | 21 | 0 | 0.0% | £8.00 | £8.00 to £8.40 |
| [Hilton Worldwide Holdings](https://jobsdato.com/companies/hilton-worldwide-holdings) | 20 | 11 | 55.0% | £13.63 | £12.71 to £15.00 |
| [EMED Group](https://jobsdato.com/companies/emed-group) | 18 | 5 | 27.8% | £13.00 | £12.71 to £14.80 |
| [Arriva](https://jobsdato.com/companies/arriva) | 15 | 9 | 60.0% | £14.80 | £12.71 to £29.00 |
| [Making Space Charity](https://jobsdato.com/companies/making-space-charity) | 15 | 5 | 33.3% | £13.12 | £13.12 to £30.00 |
| [Cancer Research UK](https://jobsdato.com/companies/cancer-research-uk-81042c) | 15 | 4 | 26.7% | £13.00 | £12.71 to £13.36 |
| [Vodafone](https://jobsdato.com/companies/vodafone) | 14 | 14 | 100.0% | £13.72 | £13.45 to £15.10 |
| [Circle Health](https://jobsdato.com/companies/circle-health) | 14 | 0 | 0.0% | £12.86 | £12.71 to £13.00 |
| [Smollan](https://jobsdato.com/companies/smollan-5a1b23) | 13 | 10 | 76.9% | £14.99 | £12.71 to £15.71 |
| [apetito](https://jobsdato.com/companies/apetito) | 12 | 12 | 100.0% | £13.45 | £13.45 to £14.09 |

## By Role Category

17 role categories with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| Role category | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| Healthcare | 418 | 386 | 92.3% | £26.50 | £5.00 to £125.00 |
| Retail and Hospitality | 226 | 68 | 30.1% | £13.00 | £8.50 to £17.30 |
| Driver | 138 | 69 | 50.0% | £13.27 | £5.00 to £21.40 |
| Customer Support | 131 | 36 | 27.5% | £13.10 | £12.75 to £15.10 |
| Care and Social Work | 76 | 26 | 34.2% | £13.05 | £8.00 to £41.12 |
| Teaching and Education | 67 | 24 | 35.8% | £10.00 | £8.00 to £56.96 |
| Internship | 48 | 17 | 35.4% | £12.71 | £8.00 to £16.14 |
| Cleaning and Housekeeping | 39 | 10 | 25.6% | £13.00 | £12.00 to £16.12 |
| Technician and Trades | 36 | 35 | 97.2% | £20.00 | £5.00 to £51.00 |
| Research and Science | 35 | 34 | 97.1% | £25.00 | £13.00 to £55.00 |
| Administrative | 32 | 16 | 50.0% | £13.29 | £9.00 to £22.00 |
| Warehouse | 29 | 15 | 51.7% | £13.29 | £12.71 to £16.00 |
| Nursing | 22 | 22 | 100.0% | £21.50 | £17.50 to £35.20 |
| Consultant | 18 | 18 | 100.0% | £90.00 | £45.00 to £195.00 |
| Sales | 8 | 7 | 87.5% | £14.00 | £13.00 to £15.45 |
| Finance and Accounting | 6 | 5 | 83.3% | £22.50 | £13.00 to £22.50 |
| Manufacturing and Production | 6 | 3 | 50.0% | £13.55 | £12.21 to £19.00 |

## By UK City

Top 20 UK cities with at least 5 qualifying UK hourly GBP ads, sorted by hourly ad count.

| City | Hourly ads | Start £13.21+ | Share £13.21+ | Median starting | Starting range |
|---|---:|---:|---:|---:|---|
| [London](https://jobsdato.com/jobs/london) | 466 | 431 | 92.5% | £25.00 | £5.00 to £195.00 |
| [Manchester](https://jobsdato.com/jobs/manchester) | 59 | 45 | 76.3% | £20.00 | £9.00 to £90.00 |
| [Birmingham](https://jobsdato.com/jobs/birmingham) | 37 | 29 | 78.4% | £25.00 | £8.00 to £120.00 |
| [Edinburgh](https://jobsdato.com/jobs/edinburgh) | 28 | 8 | 28.6% | £13.00 | £12.71 to £50.00 |
| [Leeds](https://jobsdato.com/jobs/leeds) | 26 | 17 | 65.4% | £16.54 | £12.71 to £55.00 |
| [Bristol](https://jobsdato.com/jobs/bristol) | 22 | 18 | 81.8% | £25.00 | £12.71 to £41.00 |
| [Belfast](https://jobsdato.com/jobs/belfast) | 22 | 14 | 63.6% | £13.57 | £12.21 to £36.00 |
| [Glasgow](https://jobsdato.com/jobs/glasgow) | 16 | 8 | 50.0% | £15.05 | £8.00 to £90.00 |
| [Cambridge](https://jobsdato.com/jobs/cambridge) | 15 | 10 | 66.7% | £14.00 | £12.90 to £45.00 |
| Brighton | 9 | 6 | 66.7% | £35.00 | £13.00 to £35.00 |
| Croydon | 7 | 5 | 71.4% | £15.94 | £8.00 to £27.00 |
| Carlisle | 7 | 4 | 57.1% | £13.31 | £13.00 to £19.00 |
| Inverness | 7 | 4 | 57.1% | £13.49 | £13.00 to £14.77 |
| Norwich | 6 | 4 | 66.7% | £13.85 | £8.00 to £17.00 |
| Cobham | 6 | 3 | 50.0% | £13.23 | £13.00 to £14.00 |
| Bicester | 6 | 2 | 33.3% | £13.00 | £13.00 to £19.50 |
| Hull | 6 | 2 | 33.3% | £13.02 | £13.00 to £16.16 |
| Ipswich | 6 | 2 | 33.3% | £13.00 | £9.00 to £17.50 |
| Newtownabbey | 6 | 0 | 0.0% | £13.10 | £13.10 to £13.10 |
| Scunthorpe | 5 | 2 | 40.0% | £13.00 | £12.71 to £16.55 |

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
Source: RoleFinder UK Hourly Pay vs. April 2027 National Living Wage dataset (https://jobsdato.com/data/uk-hourly-pay-2027), snapshot 2026-12-06, CC BY 4.0.
```

BibTeX:

```bibtex
@dataset{rolefinder_uk_hourly_pay_2027,
  author       = {{RoleFinder (jobsdato.com)}},
  title        = {{UK Hourly Pay vs. April 2027 National Living Wage (£13.21/hr) Open Dataset}},
  year         = {2026},
  version      = {2026-12-06},
  publisher    = {RoleFinder},
  url          = {https://jobsdato.com/data/uk-hourly-pay-2027},
  license      = {CC-BY-4.0}
}
```
