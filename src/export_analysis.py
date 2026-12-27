import argparse
from pathlib import Path
import pandas as pd

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--input",default="data/disputes.csv")
    p.add_argument("--output",default="outputs")
    a=p.parse_args()
    df=pd.read_csv(a.input,parse_dates=["dispute_date"])
    out=Path(a.output); out.mkdir(parents=True,exist_ok=True)
    df["month"]=df.dispute_date.dt.to_period("M").astype(str)
    monthly=df.groupby("month").agg(dispute_cases=("case_id","count"),
      chargebacks=("chargeback_flag","sum"),disputed_amount=("transaction_amount","sum"),
      avg_handling_minutes=("handling_time_minutes","mean")).reset_index()
    reason=df.groupby("dispute_reason").agg(cases=("case_id","count"),
      chargebacks=("chargeback_flag","sum"),amount=("transaction_amount","sum"),
      avg_handling_minutes=("handling_time_minutes","mean")).reset_index()
    merchant=df.groupby("merchant_category").agg(dispute_cases=("case_id","count"),
      chargebacks=("chargeback_flag","sum"),disputed_amount=("transaction_amount","sum"),
      repeat_dispute_cases=("repeat_dispute_flag","sum")).reset_index()
    merchant["chargeback_ratio_proxy"]=merchant.chargebacks/merchant.dispute_cases
    kpi=pd.DataFrame([{"total_dispute_cases":len(df),"chargeback_cases":int(df.chargeback_flag.sum()),
      "chargeback_share_of_disputes":df.chargeback_flag.mean(),
      "total_disputed_amount":df.transaction_amount.sum(),
      "repeat_dispute_share":df.repeat_dispute_flag.mean(),
      "unauthorized_share":df.unauthorized_flag.mean(),
      "avg_handling_minutes":df.handling_time_minutes.mean(),
      "representment_win_share":(df.case_outcome=="WON").mean()}])
    monthly.to_csv(out/"monthly_trends.csv",index=False)
    reason.to_csv(out/"reason_analysis.csv",index=False)
    merchant.to_csv(out/"merchant_analysis.csv",index=False)
    kpi.to_csv(out/"executive_kpis.csv",index=False)
    df.to_csv(out/"clean_disputes.csv",index=False)
    print(f"Exported analysis tables to {out}")

if __name__=="__main__": main()
