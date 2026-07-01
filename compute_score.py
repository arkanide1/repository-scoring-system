WEIGHTS = {
    "incoming_dependencies": 0.25,
    "cyclomatic_complexity": 0.20,
    "change_frequency": 0.15,
    "technical_debt": 0.15,
    "sensitive_content": 0.10,
    "test_presence": 0.05,
    "outgoing_dependencies": 0.05,
    "number_of_contributors": 0.05,
}

def normalize(value: float, maximum: float) -> float:
    if maximum == 0:
        return 0.0
    return min(value / maximum, 1.0)



def compute_score(features: dict, max_values: dict) -> float:
    """
    Compute the criticality score of a file
    """

    score = 0

    score += normalize(
        features["incoming_dependencies"], max_values["incoming_dependencies"]) * WEIGHTS["incoming_dependencies"]

    score += normalize(
        features["cyclomatic_complexity"], max_values["cyclomatic_complexity"]) * WEIGHTS["cyclomatic_complexity"]

    score += normalize(
        features["change_frequency"], max_values["change_frequency"]) * WEIGHTS["change_frequency"]

    score += normalize(
        features["technical_debt"], max_values["technical_debt"]) * WEIGHTS["technical_debt"]

    score += normalize(
        features["outgoing_dependencies"], max_values["outgoing_dependencies"]) * WEIGHTS["outgoing_dependencies"]

    score += normalize(
        features["number_of_contributors"], max_values["number_of_contributors"]) * WEIGHTS["number_of_contributors"]

    score += ( WEIGHTS["test_presence"] if not features["test_presence"] else 0 )

    score += ( WEIGHTS["sensitive_content"]if features["sensitive_content"] > 0 else 0 )

    return round(score * 100, 2)