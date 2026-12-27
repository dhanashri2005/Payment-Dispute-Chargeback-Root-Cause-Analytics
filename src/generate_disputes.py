import argparse
from pathlib import Path
import numpy as np
import pandas as pd

REASONS = ["RECURRING_BILLING", "UNAUTHORIZED", "PRODUCT_NOT_RECEIVED",
 "PRODUCT_NOT_AS_DESCRIBED", "DUPLICATE", "REFUND_NOT_PROCESSED", "OTHER"]
MERCHANTS = ["RETAIL", "DIGITAL_SERVICES", "TRAVEL", "FOOD_DELIVERY",
 "SUBSCRIPTION", "ELECTRONICS", "GENERAL"]
CHANNELS = ["ECOMMERCE", "POS", "MOBILE_APP", "PHONE"]
OUTCOMES = ["REFUNDED", "REPRESENTED", "WON", "LOST", "CLOSED_NO_ACTION"]

def make_data(rows=12000, months=12, seed=41):
    rng=np.random.default_rng(seed)
    start=pd.Timestamp("2025-01-01")
    dates=start+pd.to_timedelta(rng.integers(0,int(months*30.4),rows),unit="D")
    merchant=rng.choice(MERCHANTS,rows,p=[.16,.15,.12,.15,.14,.13,.15])
    channel=rng.choice(CHANNELS,rows,p=[.45,.24,.20,.11])
    recurring=(merchant=="SUBSCRIPTION") | (rng.random(rows)<.12)
    unauthorized=rng.random(rows)<.22
    reason=[]
    for i in range(rows):
        if unauthorized[i]: reason.append("UNAUTHORIZED")
        elif recurring[i] and rng.random()<.58: reason.append("RECURRING_BILLING")
        else: reason.append(rng.choice(REASONS[2:]))
    amount=np.clip(rng.lognormal(3.25,.95,rows),5,3000).round(2)
    repeat=np.where(merchant=="SUBSCRIPTION",.22,.06)+.12*unauthorized
    repeat_dispute=rng.binomial(1,np.clip(repeat,.02,.45))
    chargeback=rng.binomial(1,np.clip(.38+.12*unauthorized+.08*repeat_dispute,.05,.85))
    outcome=rng.choice(OUTCOMES,rows,p=[.30,.18,.18,.25,.09])
    handling=np.clip(rng.gamma(2.2,28,rows)+15*(np.array(reason)=="UNAUTHORIZED")+12*(np.array(reason)=="REFUND_NOT_PROCESSED"),5,360).round(1)
    return pd.DataFrame({"case_id":[f"DP-{i:07d}" for i in range(1,rows+1)],
      "dispute_date":dates,"merchant_category":merchant,"channel":channel,
      "dispute_reason":reason,"transaction_amount":amount,
      "transaction_count_proxy":rng.integers(1,30,rows),
      "repeat_dispute_flag":repeat_dispute,"unauthorized_flag":unauthorized.astype(int),
      "chargeback_flag":chargeback,"case_outcome":outcome,
      "handling_time_minutes":handling})

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--rows",type=int,default=12000)
    p.add_argument("--months",type=int,default=12)
    p.add_argument("--seed",type=int,default=41)
    p.add_argument("--output",default="data/disputes.csv")
    a=p.parse_args()
    df=make_data(a.rows,a.months,a.seed)
    out=Path(a.output); out.parent.mkdir(parents=True,exist_ok=True)
    df.to_csv(out,index=False)
    print(f"Created {len(df):,} synthetic dispute records at {out}")
