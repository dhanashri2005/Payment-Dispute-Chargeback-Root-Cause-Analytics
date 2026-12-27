# Excel PivotTable Guide

Import `data/disputes.csv` or `outputs/clean_disputes.csv` as an Excel Table.

## Pivot 1 — Monthly trend
Rows: dispute date grouped by Months. Values: Count of case_id, Sum of chargeback_flag, Sum of transaction_amount. Chart: line chart.

## Pivot 2 — Root-cause mix
Rows: dispute_reason. Values: Count of case_id, Average of chargeback_flag, Average of handling_time_minutes. Chart: bar chart by case volume.

## Pivot 3 — Merchant category
Rows: merchant_category. Values: Count of case_id, Sum of chargeback_flag, Sum of transaction_amount. Calculate proxy ratio = chargeback count / dispute count; sort by ratio or amount.

## Pivot 4 — Repeat billing and unauthorized use
Rows: dispute_reason. Columns: unauthorized_flag. Values: Count of case_id, Sum of repeat_dispute_flag.

## Executive summary
KPI cells for total cases, chargeback count/share, disputed amount, repeat-dispute share, unauthorized share, and average handling time. Label metrics as simulated.
