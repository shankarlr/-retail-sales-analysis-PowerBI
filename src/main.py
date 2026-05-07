from engine import RetailEngine
from ai_module import AuraAIModule
import os
from datetime import datetime

def run_autonomous_cycle():
    print("Initializing AuraRetail AI Orchestrator...")

    data_path = 'retail_data.csv'
    if not os.path.exists(data_path):
        print(f"Error: {data_path} not found. Please run scripts/generate_data.py first.")
        return

    # 1. Analysis Phase
    engine = RetailEngine(data_path)
    engine_results = {
        'kpis': engine.get_kpis(),
        'inventory': engine.analyze_inventory(),
        'performance': engine.analyze_performance(),
        'trends': engine.get_trends()
    }

    # 2. Intelligence Phase
    ai_agent = AuraAIModule(engine_results)
    actions = ai_agent.generate_autonomous_actions()
    summary = ai_agent.get_strategic_summary()

    # 3. Execution/Logging Phase
    log_file = 'actions_log.txt'
    with open(log_file, 'w') as f:
        f.write(f"--- AuraRetail AI Autonomous Execution Log ---\n")
        f.write(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write(f"{summary}\n\n")
        f.write(f"DEPLOYED ACTIONS:\n")
        for i, action in enumerate(actions, 1):
            f.write(f"{i}. [{action['priority']}] {action['type']}: {action['description']}\n")
            f.write(f"   Expected Impact: {action['impact']}\n")

    print(f"Autonomous cycle complete. {len(actions)} actions deployed to {log_file}.")

if __name__ == "__main__":
    run_autonomous_cycle()
