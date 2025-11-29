import json, os
import pandas as pd

DATA_PATH = "data/sample_ads.csv"
OUT_DIR = "reports"
os.makedirs(OUT_DIR, exist_ok=True)

def load_and_summarize(path=DATA_PATH):
    df = pd.read_csv(path, parse_dates=['date'])
    df = df[df['spend'] > 0]
    summary = {
        "n_rows": int(len(df)),
        "n_campaigns": int(df['campaign_name'].nunique()),
        "top_campaigns": df.groupby('campaign_name')['spend'].sum().sort_values(ascending=False).head(5).to_dict()
    }
    return df, summary

def naive_insights(df, summary):
    latest = df['date'].max()
    recent = df[df['date'] >= (latest - pd.Timedelta(days=7))]
    prior = df[(df['date'] < (latest - pd.Timedelta(days=7))) & (df['date'] >= (latest - pd.Timedelta(days=14)))]
    def agg_roas(d): return d.groupby('campaign_name').agg({'spend':'sum','revenue':'sum'}).assign(roas=lambda x: x['revenue']/x['spend'].replace(0,1))
    r = agg_roas(recent) if len(recent)>0 else pd.DataFrame()
    p = agg_roas(prior) if len(prior)>0 else pd.DataFrame()
    insights = []
    for campaign in set(list(r.index) + list(p.index)):
        r_roas = float(r.loc[campaign,'roas']) if campaign in r.index else None
        p_roas = float(p.loc[campaign,'roas']) if campaign in p.index else None
        if r_roas is not None and p_roas is not None and p_roas>0 and (p_roas - r_roas)/p_roas > 0.15:
            insights.append({
                "campaign": campaign,
                "issue": "ROAS dropped >15% vs prior week",
                "prior_roas": round(p_roas,2),
                "recent_roas": round(r_roas,2)
            })
    return insights

def simple_creatives(df):
    ctr_by_campaign = df.groupby('campaign_name').agg({'clicks':'sum','impressions':'sum'}).assign(ctr=lambda x: x['clicks']/x['impressions'].replace(0,1))
    low = ctr_by_campaign[ctr_by_campaign['ctr'] < 0.01].reset_index()
    creatives = {}
    for c in low['campaign_name'].tolist():
        creatives[c] = [{
            "headline": "Limited time — 20% OFF today",
            "body": "Free shipping on orders above ₹999. Limited stock.",
            "cta": "Shop now"
        }]
    return creatives

def main():
    print("Loading data...")
    df, summary = load_and_summarize()
    print("Summary:", summary)
    insights = naive_insights(df, summary)
    creatives = simple_creatives(df)

    with open(os.path.join(OUT_DIR,'insights.json'),'w') as f:
        json.dump(insights,f,indent=2)
    with open(os.path.join(OUT_DIR,'creatives.json'),'w') as f:
        json.dump(creatives,f,indent=2)

    print("Outputs saved into 'reports' folder!")

if __name__ == "__main__":
    main()
