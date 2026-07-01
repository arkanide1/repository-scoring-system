from pathlib import Path
import argparse
import csv

from feature_extractor import extract_features
from compute_score import compute_score


parser = argparse.ArgumentParser(description="Repository Criticality Scorer")
parser.add_argument("repo", help="Path to the repository")
args = parser.parse_args()

repo_path = Path(args.repo).resolve()
files = list(repo_path.rglob("*.py"))


# Extract features & compute scores

all_features = [
    extract_features(file, repo_path)
    for file in files
]

max_values = {
    "incoming_dependencies": max(f["incoming_dependencies"] for f in all_features),
    "outgoing_dependencies": max(f["outgoing_dependencies"] for f in all_features),
    "cyclomatic_complexity": max(f["cyclomatic_complexity"] for f in all_features),
    "change_frequency": max(f["change_frequency"] for f in all_features),
    "number_of_contributors": max(f["number_of_contributors"] for f in all_features),
    "technical_debt": max(f["technical_debt"] for f in all_features),
}

results = []

for features in all_features:
    results.append({
        "file": features["file"].relative_to(repo_path),
        "incoming_dependencies": features["incoming_dependencies"],
        "outgoing_dependencies": features["outgoing_dependencies"],
        "cyclomatic_complexity": features["cyclomatic_complexity"],
        "change_frequency": features["change_frequency"],
        "number_of_contributors": features["number_of_contributors"],
        "test_presence": features["test_presence"],
        "technical_debt": features["technical_debt"],
        "sensitive_content": features["sensitive_content"],
        "score": compute_score(features, max_values),
    })

# Sort by score (descending)

results.sort(key=lambda x: x["score"], reverse=True)

# Save CSV

results_dir = Path(__file__).parent / "results"
results_dir.mkdir(exist_ok=True)

output_file = results_dir / f"{repo_path.name}_criticality_scores.csv"

fieldnames = [
    "file",
    "incoming_dependencies",
    "outgoing_dependencies",
    "cyclomatic_complexity",
    "change_frequency",
    "number_of_contributors",
    "test_presence",
    "technical_debt",
    "sensitive_content",
    "score",
]

with open(output_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(results)

# Display ranking

print("\nRepository Criticality Ranking\n")

for rank, result in enumerate(results, start=1):
    print(
        f"{rank:2d}. "
        f"{str(result['file']):45} "
        f"{result['score']:6.2f}"
    )

print(f"\nResults saved to: {output_file}")