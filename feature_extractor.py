from pathlib import Path
import ast
import subprocess
import re

# Feature Extraction

def extract_outgoing_dependencies(file_path: Path) -> int:
    """
    Number of modules imported by this file.
    """

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            tree = ast.parse(f.read())

        return sum(
            isinstance(node, (ast.Import, ast.ImportFrom))
            for node in ast.walk(tree)
        )

    except (SyntaxError, UnicodeDecodeError, FileNotFoundError):
        return 0


def extract_incoming_dependencies(file_path: Path, repo_path: Path) -> int:
    """
    Number of repository files importing this file.
    """

    target = file_path.stem
    count = 0

    for source_file in repo_path.rglob("*.py"):

        if source_file == file_path:
            continue

        try:
            with open(source_file, "r", encoding="utf-8") as f:
                tree = ast.parse(f.read())

            imported = False

            for node in ast.walk(tree):

                if isinstance(node, ast.Import):

                    for alias in node.names:
                        module = alias.name.split(".")[-1]

                        if module == target:
                            imported = True
                            break

                elif isinstance(node, ast.ImportFrom):

                    # from extract import ...
                    if node.module:
                        module = node.module.split(".")[-1]

                        if module == target:
                            imported = True

                    # from .extract import ...
                    for alias in node.names:
                        if alias.name == target:
                            imported = True

                if imported:
                    count += 1
                    break

        except (SyntaxError, UnicodeDecodeError):
            continue

    return count

def extract_cyclomatic_complexity(file_path: Path) -> int:
    """
    Estimate the cyclomatic complexity of a Python file.

    Complexity starts at 1 and increases for each control-flow structure.
    """

    if file_path.suffix != ".py":
        return 0

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            tree = ast.parse(f.read())

        complexity = 1

        decision_nodes = (
            ast.If,
            ast.For,
            ast.While,
            ast.Try,
            ast.ExceptHandler,
            ast.With,
            ast.AsyncWith,
            ast.BoolOp,
            ast.IfExp,
            ast.Match,
        )

        for node in ast.walk(tree):
            if isinstance(node, decision_nodes):
                complexity += 1

        return complexity

    except (SyntaxError, UnicodeDecodeError, FileNotFoundError):
        return 0


def extract_change_frequency(file_path: Path, repo_path: Path) -> int:
    """
    Return the number of Git commits that modified the file.
    """

    try:
        result = subprocess.run(
            [
                "git",
                "-C",
                str(repo_path),
                "log",
                "--oneline",
                "--",
                str(file_path.relative_to(repo_path)),
            ],
            capture_output=True,
            text=True,
            check=True,
        )

        return len(result.stdout.splitlines())

    except (subprocess.CalledProcessError, ValueError):
        return 0


def extract_number_of_contributors(file_path: Path, repo_path: Path) -> int:
    """
    Return the number of distinct contributors who modified the file.
    """

    try:
        result = subprocess.run(
            [
                "git",
                "-C",
                str(repo_path),
                "log",
                "--format=%an",
                "--",
                str(file_path.relative_to(repo_path)),
            ],
            capture_output=True,
            text=True,
            check=True,
        )

        authors = {
            author.strip()
            for author in result.stdout.splitlines()
            if author.strip()
        }

        return len(authors)

    except (subprocess.CalledProcessError, ValueError):
        return 0


def extract_test_presence(file_path: Path, repo_path: Path) -> bool:
    """
    Return True if a corresponding test file exists.
    """

    filename = file_path.stem

    possible_names = {
        f"test_{filename}.py",
        f"{filename}_test.py",
    }

    for test_file in repo_path.rglob("*.py"):
        if test_file.name in possible_names:
            return True

    return False


def extract_technical_debt(file_path: Path) -> int:
    """
    Return the number of technical debt markers
    (TODO, FIXME, HACK, XXX) found in the file.
    """

    markers = re.compile(r"\b(TODO|FIXME|HACK|XXX)\b", re.IGNORECASE)

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()

        return len(markers.findall(content))

    except (UnicodeDecodeError, FileNotFoundError):
        return 0


def extract_sensitive_content(file_path: Path) -> int:
    """
    Return the number of potential secrets found in the file.
    """

    patterns = [
        r"api[_-]?key",
        r"secret",
        r"password",
        r"passwd",
        r"token",
        r"access[_-]?key",
        r"client[_-]?secret",
        r"private[_-]?key",
        r"AKIA[0-9A-Z]{16}",                # AWS Access Key
        r"-----BEGIN PRIVATE KEY-----",     # Private key
    ]

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()

        count = 0

        for pattern in patterns:
            count += len(
                re.findall(pattern, content, flags=re.IGNORECASE)
            )

        return count

    except (UnicodeDecodeError, FileNotFoundError):
        return 0
    


def extract_features(file: Path, repo_path: Path) -> dict:
    return {
        "file": file,
        "incoming_dependencies": extract_incoming_dependencies(file, repo_path),
        "outgoing_dependencies": extract_outgoing_dependencies(file),
        "cyclomatic_complexity": extract_cyclomatic_complexity(file),
        "change_frequency": extract_change_frequency(file, repo_path),
        "number_of_contributors": extract_number_of_contributors(file, repo_path),
        "test_presence": extract_test_presence(file, repo_path),
        "technical_debt": extract_technical_debt(file),
        "sensitive_content": extract_sensitive_content(file),
    }