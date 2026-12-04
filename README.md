# US Private Foundations and Nonprofit Grantmakers Form 990-PF Sample (5,000 Verified Organizations, 2026)

5,000 US private foundations that paid grants in their latest IRS Form 990-PF return. Each row gives the foundation's EIN, its legal name, city and state, total assets, grants paid in the latest year, the number of grants listed, the typical grant, the causes it funds, its NTEE code and cause where the IRS gives one, its foundation status, the tax year and filing date, the IRS record it comes from, and its pages on SpecStream.

DOI: [10.5281/zenodo.24826828](https://doi.org/10.5281/zenodo.24826828)

Together these foundations hold $370.67 billion in assets and paid $23.27 billion in grants in their latest year, across 185,532 listed grants, in 52 states and territories. They are drawn from [129,222 private foundations and 2,471,755 grants](https://specstream.ai/data/funders) on SpecStream.

## In numbers

| Measure | Value |
|:---|:---|
| Foundations | 5,000 |
| Total assets | $370.67 billion |
| Grants paid in the latest year | $23.27 billion |
| Grants listed in the latest returns | 185,532 |
| Median assets | $2,219,225 |
| Median grants paid | $169,268 |
| Foundations paying $1 million or more a year | 1,325 |
| Foundations paying $10 million or more a year | 380 |
| Rows with an NTEE code | 3,491 |

## What the data shows

* The causes funded most often: Education (2,345), human services (1,704), arts, culture and humanities (1,520), philanthropy, voluntarism and grantmaking foundations (1,096), health care (913).
* New York 517, Florida 459, California 376, Texas 349, Pennsylvania 285: the five states with the most foundations in the file.
* 4,638 are private nonoperating foundations, the grantmaking kind; 115 are private operating foundations.
* 3,940 rows come from a return for tax year 2025 and 1,056 from tax year 2024.
* The largest grantmakers by grants paid: Lilly Endowment Inc $3,864,431,404; The Susan Thompson Buffett Foundation $1,460,871,411; The Leona M and Harry B Helmsley Charitable Trust $440,927,206; Good Ventures Foundation $306,706,819; WK Kellogg Foundation $303,853,453.

## Files

| File | Rows | Format |
|:---|:---|:---|
| `us_foundations_grantmakers_990pf_2026.csv` | 5,000 | UTF 8 CSV with a header row |
| `us_foundations_grantmakers_990pf_2026.parquet` | 5,000 | Parquet, zstd, dollars and counts as integers |

## Columns

| Column | Meaning |
|:---|:---|
| `ein` | Employer Identification Number of the foundation, read as text |
| `foundation`, `city`, `state` | Legal name as filed, and its city and state |
| `total_assets_usd` | Total assets at the end of the tax year |
| `grants_paid_latest_year_usd` | Grants paid in the latest tax year |
| `grants_listed_latest_return` | Grants to organizations listed in that return |
| `typical_grant_usd` | Median listed grant |
| `causes_funded` | Causes of the organizations it funded |
| `ntee_code`, `ntee_cause` | The foundation's own NTEE code and cause, where the IRS gives one |
| `foundation_status` | IRS foundation status |
| `tax_year`, `latest_filing_date` | Tax year of the latest return and the date it was filed |
| `irs_source_url` | The foundation's record in the IRS Tax Exempt Organization Search |
| `specstream_foundation_url` | Its grants on SpecStream, recipient by recipient |
| `specstream_nonprofit_url` | Its finances by year on SpecStream, empty for 172 rows |

## How the 5,000 were picked

The full list holds 129,222 foundations; 41,583 have a public page on SpecStream. From those, 1,791 names that read as a person or a trustee were left out, then 4,196 names with no organization word, written as a trust under a will or with an account number, and 351 that paid no grants. That left 35,245 foundations. The 1,000 largest by grants paid are all in the file; the other 4,000 are taken at even steps through the rest, ranked by grants paid, so the file runs from the largest endowments down to foundations paying $68 a year. Street and ZIP are left out.

## Checks

Both files were checked by script before upload: exactly 5,000 rows, 0 email addresses, 0 phone numbers and 0 "@" characters in any cell of the CSV or the Parquet, no name that reads as a person, and strict UTF 8.

## The full data on SpecStream

* [Foundation grants](https://specstream.ai/data/funders): 129,222 private foundations and 2,471,755 grants, with a page for every cause in every state. The newest 100 rows are $15, the Monthly Pro Pass is $49 a month (5,000 rows a month and API access), and the full list is $1,372.22.
* [Nonprofit organizations](https://specstream.ai/data/nonprofit-organizations): 737,995 US tax exempt organizations with revenue, expenses and assets by year.
* By API: `GET https://api.specstream.ai/v1/data/lists?page=/data/funders` describes the list with its row count and price, and `GET /v1/data/lists/rows` returns the rows with an API key. New accounts get $2 of credit, no card: [sign up](https://specstream.ai/signup).
* The [Search API](https://specstream.ai/docs/search-api) answers questions about a foundation or a grantee from the live web, with a source for each value. [Search packs](https://specstream.ai/deals#packs) start at 80,000 fast searches for $49, paid once.

## Source and license

Source: IRS Form 990-PF returns filed electronically from 2024 to 2026, with NTEE codes and foundation status from the IRS Exempt Organizations Business Master File, read on December 4, 2026. The sample is published by SpecStream SAS under CC BY 4.0. Cite it as: SpecStream SAS (2026). US Private Foundations and Nonprofit Grantmakers Form 990-PF Sample (5,000 Verified Organizations, 2026). Zenodo. https://doi.org/10.5281/zenodo.24826828

## Same data elsewhere

[Hugging Face](https://huggingface.co/datasets/SpecStreamAI/us-foundations-grantmakers-990pf-2026), [Kaggle](https://www.kaggle.com/datasets/specstream/us-foundations-grantmakers-990pf-2026), [GitHub](https://github.com/specstream/us-foundations-grantmakers-990pf-python) and [Zenodo](https://doi.org/10.5281/zenodo.24826828). The GitHub repository adds a Python script to find foundations by state, cause and grant size.

## Run the discovery script

`find_funders.py` uses only the Python standard library.

```bash
python find_funders.py --state CA --cause Education --min-grants-paid 1000000 --top 10
python find_funders.py --state NY --typical-grant 25000 100000 --sort assets --top 10
```

It prints the matching foundations with assets, grants paid, typical grant and their grants page on SpecStream. Run `python find_funders.py --help` for every option.

## License

Data: CC BY 4.0. Code: MIT.
