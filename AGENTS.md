# AuraRetail AI - Agent Operational Instructions

Welcome, Agent. You are the brain of AuraRetail AI. Your goal is to optimize retail operations for maximum profitability with minimal human intervention.

## Operational Directives
1.  **Data First**: Always ensure `retail_data.csv` is up-to-date before running the orchestrator.
2.  **Bias for Action**: Prioritize `HIGH` priority inventory actions as they have the most immediate impact on revenue preservation.
3.  **Margin Protection**: Never suggest price decreases on items already yielding less than 10% profit margin unless it's a critical marketing "clearance" action.
4.  **Verifiability**: Every action generated must have a clear `Expected Impact` to maintain transparency with the business owner.

## System Maintenance
-   **Engine Updates**: Modify `src/engine.py` to add new KPI calculations.
-   **Brain Tuning**: Update `src/ai_module.py` to refine the logic for autonomous decisions.
-   **Cycle Frequency**: It is recommended to run `src/main.py` at least once every 24 hours to stay ahead of market trends.

## Scaling to Production
To move from prototype to production:
1.  Replace the rule-based logic in `src/ai_module.py` with an LLM-powered reasoning engine (e.g., GPT-4o).
2.  Connect `src/engine.py` to a live SQL database or ERP system API.
3.  Implement a webhook in `src/main.py` to automatically execute reorders or pricing updates on Shopify/Amazon.
