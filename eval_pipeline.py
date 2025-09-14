import json
import pandas as pd
import os

from scorers import (
    score_instruction_following,
    score_hallucination,
    score_assumption,
    score_coherence,
)
from report import generate_heatmap, generate_bar_chart

# Paths
DATA_FILE = "sample_data.json"
OUTPUT_DIR = "data"
RESULTS_FILE = os.path.join(OUTPUT_DIR, "results.csv")

def evaluate_agents():
    # Load dataset
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    results = []

    for item in data["agents"]:
        agent_id = item["agent_id"]
        prompt = item["prompt"]
        response = item["response"]

        # Compute scores
        scores = {
            "agent_id": agent_id,
            "instruction": score_instruction_following(prompt, response),
            "hallucination": score_hallucination(prompt, response),
            "assumption": score_assumption(prompt, response),
            "coherence": score_coherence(prompt, response),
        }
        results.append(scores)

    # Save results
    df = pd.DataFrame(results)
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
    df.to_csv(RESULTS_FILE, index=False)

    print("\n✅ Evaluation complete! Results saved to", RESULTS_FILE)
    print("\n📊 Leaderboard (average score per agent):\n")
    leaderboard = df.set_index("agent_id").mean(axis=1).sort_values(ascending=False)
    print(leaderboard)

    # Generate visuals
    generate_heatmap(df, os.path.join(OUTPUT_DIR, "heatmap.png"))
    generate_bar_chart(df, os.path.join(OUTPUT_DIR, "bar_chart.png"))
    print("\n📈 Heatmap and bar chart saved in 'data/' folder.")

if __name__ == "__main__":
    evaluate_agents()
