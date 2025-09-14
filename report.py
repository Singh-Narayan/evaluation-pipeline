import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

def generate_heatmap(df: pd.DataFrame, out_file: str):
    plt.figure(figsize=(8, 6))
    sns.heatmap(df.set_index("agent_id"), annot=True, cmap="YlGnBu", cbar=True)
    plt.title("Agent Evaluation Heatmap")
    plt.tight_layout()
    plt.savefig(out_file)
    plt.close()

def generate_bar_chart(df: pd.DataFrame, out_file: str):
    averages = df.set_index("agent_id").mean(axis=1).sort_values(ascending=False)
    plt.figure(figsize=(8, 6))
    averages.plot(kind="bar", color="skyblue")
    plt.title("Average Score per Agent")
    plt.ylabel("Score")
    plt.tight_layout()
    plt.savefig(out_file)
    plt.close()
