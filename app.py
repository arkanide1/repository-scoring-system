from pathlib import Path

import pandas as pd
from flask import Flask, render_template, abort

app = Flask(__name__)

BASE_DIR = Path(__file__).parent
RESULTS_DIR = BASE_DIR / "results"



@app.route("/")
def index():

    repositories = []

    for csv_file in sorted(RESULTS_DIR.glob("*_criticality_scores.csv")):

        df = pd.read_csv(csv_file)

        repositories.append({
            "name": csv_file.stem.replace("_criticality_scores", ""),
            "files": len(df),
            "average_score": round(df["score"].mean(), 2),
            "max_score": round(df["score"].max(), 2),
        })

    return render_template(
        "index.html",
        repositories=repositories
    )


# ------------------------------------------------------------------
# Repository page
# ------------------------------------------------------------------

@app.route("/repository/<repo_name>")
def repository(repo_name):

    csv_path = RESULTS_DIR / f"{repo_name}_criticality_scores.csv"

    if not csv_path.exists():
        abort(404)

    df = pd.read_csv(csv_path)

    df = df.sort_values(
        by="score",
        ascending=False
    )

    stats = {
        "files": len(df),
        "average": round(df["score"].mean(), 2),
        "maximum": round(df["score"].max(), 2),
        "minimum": round(df["score"].min(), 2),
    }

    return render_template(
        "repository.html",
        repository=repo_name,
        stats=stats,
        rows=df.to_dict(orient="records"),
    )


# ------------------------------------------------------------------
# Run
# ------------------------------------------------------------------

if __name__ == "__main__":
    app.run(debug=True)