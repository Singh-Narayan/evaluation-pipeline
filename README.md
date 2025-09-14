# Evaluation Pipeline

This project is an evaluation pipeline for testing different scoring functions on text data.  
It includes scripts for running evaluations, scoring models, and generating reports/visualizations.

---

## 📂 Project Structure

agent_eval/
│
├── data/ # Data and results
│ ├── sample.csv # Example input data
│ ├── results.csv # Evaluation results
│ ├── heatmap.png # Visualization output
│
├── scorers.py # Scoring functions
├── eval_pipeline.py # Main evaluation pipeline
├── report.py # Report generation and visualization
├── requirements.txt # Project dependencies
└── README.md # Project documentation


---

## 🚀 Features
- Multiple scoring functions for evaluating text similarity.
- Evaluation pipeline for running experiments.
- Report generation with visualizations (heatmaps, CSV results).

---

## 📦 Installation
Clone the repository and install dependencies:

```bash
git clone https://github.com/your-username/evaluation-pipeline.git
cd evaluation-pipeline
pip install -r requirements.txt


Run the evaluation pipeline:
python eval_pipeline.py

Generate reports:
python report.py

results.csv → contains evaluation metrics.

heatmap.png → visualization of scores.


---

### 2. Delete the existing GitHub repo
Go to your GitHub repo page  
➡️ **Settings → General → Danger Zone → Delete this repository**  
Type the repo name `evaluation-pipeline` to confirm deletion.

---

### 3. Create a new repo with the same name
- On GitHub, click **New repository**  
- Name it **evaluation-pipeline**  
- Keep it **public**  
- Don’t add README (you already have one locally).  

---

### 4. Push from VS Code
Now in your VS Code terminal:

```sh
cd C:\Users\NARAYAN SINGH\Desktop\codeforces\agent_eval
git init
git add .
git commit -m "Initial commit with evaluation pipeline"
git branch -M main
git remote add origin https://github.com/Singh-Narayan/evaluation-pipeline.git
git push -u origin main