📘 Agentic Facebook Ads Performance Analyst

Automated ROAS Diagnosis • Insight Generation • Creative Recommendations

















🧠 Overview



The Agentic Facebook Ads Analyst is a beginner-friendly, production-structured pipeline that analyzes Facebook Ads performance using your CSV dataset. It automatically:



📉 Detects ROAS drops (recent 7 days vs prior 7 days)



📊 Identifies low-CTR campaigns



💡 Generates creative recommendations



📁 Produces structured reports for marketers



This project is designed as the foundation for a multi-agent LLM system, but works fully without external API calls — perfect for students, beginners, and portfolio projects.



🏗️ Architecture

kasparro-agentic-fb-analyst/

│

├── data/

│   └── sample\_ads.csv            # Your dataset

│

├── src/

│   ├── agents/                   # Future agentic modules

│   └── run.py                    # Main orchestrator

│

├── reports/

│   ├── insights.json             # ROAS drop insights

│   └── creatives.json            # Creative recommendations

│

├── scripts/

│   └── preview.py                # Inspect CSV structure

│

├── logs/                         # (Optional) logging

├── config/                       # (Optional) configs

├── tests/                        # (Optional) unit tests

└── README.md                     # Project documentation



📊 Dataset Requirements



Your CSV must contain these columns:



Column	Description

campaign\_name	Campaign name

adset\_name	Adset name

date	Daily date

spend	Amount spent

impressions	Number of impressions

clicks	Clicks

ctr	Click-through rate

purchases	Purchases / conversions

revenue	Revenue generated

roas	Return on ad spend

creative\_type	Video / Image / Carousel

creative\_message	Ad copy text

audience\_type	Lookalike / Broad / Retarget

platform	Facebook / Instagram

country	Market



Use scripts/preview.py to inspect your dataset.



🚀 Quick Start

1️⃣ Install requirements

pip install pandas



2️⃣ Add your dataset



Place file inside:



data/sample\_ads.csv





If your file has a different name, update DATA\_PATH in src/run.py.



3️⃣ Run the analysis

python src/run.py





Expected output:



Loading data...

Summary: {...}

Outputs saved into 'reports' folder!



📂 Generated Outputs

📁 reports/insights.json



Contains detected ROAS drops \& insights.



Example:



\[

&nbsp; {

&nbsp;   "campaign": "Men ComfortMax Launch",

&nbsp;   "issue": "ROAS dropped >15% vs prior week",

&nbsp;   "prior\_roas": 3.54,

&nbsp;   "recent\_roas": 2.80

&nbsp; }

]



📁 reports/creatives.json



Contains creative recommendations for low-CTR campaigns.



Example:



{

&nbsp; "Men ComfortMax Launch": \[

&nbsp;   {

&nbsp;     "headline": "Limited time — 20% OFF today",

&nbsp;     "body": "Free shipping on orders above ₹999. Limited stock.",

&nbsp;     "cta": "Shop now"

&nbsp;   }

&nbsp; ]

}



🔧 Technical Design

✔ ROAS Analysis



Compares:



Last 7 days vs



Prior 7 days



If ROAS drop > 15%, add to insights.



✔ Creative Agent



Flags campaigns with:



CTR < 1%



Then generates:



Headline



Body text



CTA suggestions



🧪 Reproducibility



Use this command:



python src/run.py





Everything is deterministic \& beginner-friendly.



🐙 GitHub Submission (Required Format)

Commit your work

git add .

git commit -m "feat: working fb ads analyst"

git commit -am "docs: add README"

git commit -am "chore: small tweaks"



Tag your release

git tag -a v1.0 -m "v1.0 submission"



Get commit hash

git rev-parse --short HEAD



Push to GitHub

git push -u origin main

git push origin --tags



📌 Roadmap (Future Work)

Agent Upgrades



Planner Agent



Data Agent



Insight Agent



Evaluator Agent



Creative Generator Agent (LLM-powered)



Analytics Enhancements



CAC / MER analysis



Funnel conversion analysis



MMM / incremental lift modeling



Creative Intelligence



Multi-language creative recommendations



Visual analysis (image metadata)



🙌 Author



Beginner-friendly implementation of an Agentic Marketing Intelligence System.

