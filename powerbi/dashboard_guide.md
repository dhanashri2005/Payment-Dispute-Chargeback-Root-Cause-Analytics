# Power BI Executive Dashboard Guide

Import `outputs/clean_disputes.csv`, `monthly_trends.csv`, `reason_analysis.csv`, and `merchant_analysis.csv`.

## Page 1: Executive Overview
KPI cards: dispute cases, chargeback cases/share, disputed amount, average handling time. Line chart: monthly dispute and chargeback counts. Bar chart: disputed amount by merchant category. Donut: dispute reason mix.

## Page 2: Root Cause & Prevention
Bar chart: case volume by reason. Matrix: reason × channel with count and amount. Cards: repeat-dispute and unauthorized-use share. Drill-through to synthetic case records.

## Page 3: Merchant & Operations
Merchant table with dispute count, chargeback count, ratio proxy, disputed amount, repeat cases. Bar chart: average handling time by reason. Outcome chart: WON / LOST / REFUNDED / REPRESENTED / CLOSED_NO_ACTION.

## Example DAX
```DAX
Dispute Cases = COUNTROWS('clean_disputes')
Chargeback Cases = CALCULATE(COUNTROWS('clean_disputes'), 'clean_disputes'[chargeback_flag] = 1)
Chargeback Share = DIVIDE([Chargeback Cases], [Dispute Cases], 0)
Disputed Amount = SUM('clean_disputes'[transaction_amount])
Repeat Dispute Cases = CALCULATE(COUNTROWS('clean_disputes'), 'clean_disputes'[repeat_dispute_flag] = 1)
Unauthorized Cases = CALCULATE(COUNTROWS('clean_disputes'), 'clean_disputes'[unauthorized_flag] = 1)
Average Handling Minutes = AVERAGE('clean_disputes'[handling_time_minutes])
```
Rename imported data table to `clean_disputes` before using measures.
