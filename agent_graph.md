\# Agent Graph — kasparro-agentic-fb-analyst



Planner -> Data Agent -> Insight Agent -> Evaluator -> Creative Generator



Data flow:

1\. Planner receives CLI instruction and decomposes tasks.

2\. Data Agent loads data (config.data\_path) and summarizes.

3\. Insight Agent generates hypotheses (Think→Analyze→Conclude).

4\. Evaluator quantitatively validates hypotheses, assigns confidence.

5\. Creative Generator produces new creatives for low-CTR campaigns.



Outputs: reports/insights.json, reports/creatives.json, logs/



