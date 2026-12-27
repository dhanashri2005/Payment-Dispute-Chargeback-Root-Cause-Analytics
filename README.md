# Payment Dispute & Chargeback Root-Cause Analytics
**SQL | Excel | Power BI | Dispute Operations Analytics**

Portfolio project: generate 12,000 synthetic dispute records, analyze dispute and chargeback patterns with SQL, export Excel PivotTable-ready summaries, and create a Power BI executive dashboard.

> **Data transparency:** This project uses simulated data only. Records do not represent real bank, cardholder, merchant, or network data. Any impact estimates are scenario-based, not measured operational results.

## Business question
Which dispute reasons, merchant categories, and transaction patterns contribute most to chargeback volume—and what prevention or service changes could reduce avoidable disputes?

## Workflow
1. Generate 12 months of synthetic dispute records with reason, merchant category, amount, channel, outcome, repeat-billing indicator, unauthorized-use indicator, and handling time.
2. Analyze dispute volumes, reason mix, merchant chargeback ratio proxies, repeat billing, unauthorized fraud, and handling time with SQL.
3. Export summaries for Excel PivotTables and charts.
4. Build a Power BI dashboard with trends, root-cause views, merchant comparisons, and operations KPIs.
5. Recommend targeted prevention actions and document assumptions.

## Repository structure
```text
payment-dispute-chargeback-analytics/
├── data/                       # Generated data (not committed)
├── sql/                        # Schema and analysis queries
├── src/                        # Dataset generator and export script
├── excel/                      # PivotTable dashboard guide
├── powerbi/                    # Dashboard guide and DAX
├── outputs/                    # CSV exports created locally
├── requirements.txt
└── README.md
```

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt

python src/generate_disputes.py --rows 12000 --months 12 --output data/disputes.csv
python src/export_analysis.py --input data/disputes.csv --output outputs
```

## Outputs
- Monthly dispute and chargeback trends
- Dispute reason distribution
- Merchant category dispute ratio proxy and disputed exposure
- Repeat billing vs. unauthorized-use breakdown
- Case outcomes and average handling time
- Executive KPI summary and clean data export for Excel / Power BI

## Dashboard KPIs
Total disputes, chargeback cases/share, disputed amount, repeat-dispute share, unauthorized-use share, average handling time, and representment win share.

## Prevention ideas
- Recurring-payment reminders and cancellation confirmation
- Merchant monitoring for elevated dispute ratios
- Clearer transaction descriptors and customer notifications
- Additional review of repeated disputes or suspicious unauthorized-use patterns
- Self-service dispute status and billing clarification

## Limitations
- Synthetic data is not representative of actual issuer or payment-network performance.
- The merchant ratio is a portfolio exercise using generated denominators.
- Estimated reductions must be based on explicit assumptions, not presented as proven results.
- This project demonstrates analytics skills, not live bank policy or production dispute handling.

## Resume wording (after running and validating)
“Analyzed 12K synthetic payment-dispute records using SQL and Excel-ready summaries to segment repeat-billing and unauthorized-use drivers; designed Power BI KPI views for dispute trends, merchant risk, chargeback exposure, and case handling time.”

Only add a quantified reduction if you run a documented scenario analysis and label it as estimated—not realized.
