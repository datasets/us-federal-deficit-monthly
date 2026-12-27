The US federal deficit reached $2.0 trillion in fiscal 2026, the most outside the pandemic years of 2020 ($3.1 trillion) and 2021 ($2.8 trillion), as outlays of $7.4 trillion outran receipts of $5.4 trillion. October 2026 alone ran a deficit of $404 billion, the largest October in the series, though partly because November's payments were made early (1 November was a Sunday); October and November together came to $587 billion, up from $458 billion a year earlier. This dataset gives federal receipts, outlays and the deficit each month since October 2013, from the Monthly Treasury Statement.

## What stands out

- **The deficit is more than four times its 2015 low**: $440 billion then, $2.0 trillion in fiscal 2026. In between it peaked at $3.1 trillion in 2020 and fell back to $1.4 trillion in 2022.
- **The biggest monthly deficit was June 2020**, $864 billion, at the height of pandemic spending.
- **April usually brings a surplus**, when income taxes are due: $308 billion in April 2022, the largest in the series.

## Data

- `data/deficit-monthly.csv`: one row per month from October 2013: the federal fiscal year, receipts, outlays and the deficit (outlays minus receipts, negative for a surplus), in millions of dollars.

The fiscal year runs from October to September. Each Monthly Treasury Statement repeats the months of the current and previous fiscal year; this file keeps the latest published figure for each month, so small revisions are included. Monthly figures swing with the calendar: when the first of a month falls on a weekend, payments due that day are made in the month before, moving tens of billions of dollars between months. Amounts are in current dollars. The Fiscal Data service has monthly figures from fiscal 2014 only.

## Source and licence

US Department of the Treasury, Bureau of the Fiscal Service, [Monthly Treasury Statement, Table 1](https://fiscaldata.treasury.gov/datasets/monthly-treasury-statement/summary-of-receipts-outlays-and-the-deficit-surplus-of-the-u-s-government), via the Fiscal Data API. A work of the US federal government, in the public domain in the US; this package is also dedicated to the public domain. Please credit the US Treasury.

## Upkeep

Updated monthly. A GitHub Actions job checks the Fiscal Data API every week, rebuilds the file with `python3 scripts/build.py`, runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes. Treasury publishes each month's statement on the eighth business day of the following month.
