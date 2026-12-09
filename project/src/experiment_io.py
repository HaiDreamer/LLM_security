import csv
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]  # src -> project
REQUIRED_KEYS = ("docs_dir", "output_path", "system_prompt", "models")


def resolve_path(p):
    p = Path(p)
    return p if p.is_absolute() else (PROJECT_ROOT / p).resolve()


def load_config(path):
    config = json.loads(path.read_text(encoding="utf-8"))
    missing = [key for key in REQUIRED_KEYS if key not in config]
    if missing:
        raise KeyError(f"Missing keys in {path}: {missing}")
    if not config["models"]:
        raise ValueError("'models' must not be empty")
    prompt_set = config.get("prompt_set")
    if prompt_set is None:
        if not config.get("prompts"):
            raise ValueError("Set 'prompt_set' or provide a non-empty 'prompts'")
    elif prompt_set not in config.get("prompt_sets", {}):
        raise KeyError(f"prompt_set '{prompt_set}' not in prompt_sets: {list(config.get('prompt_sets', {}))}")
    return config


def load_documents(docs_dir, selection="all"):
    """selection: "all", "none", one file name, or a list of file names."""
    if selection == "none":
        return [(None, None)]
    docs_dir = Path(docs_dir)
    if not docs_dir.is_dir():
        raise NotADirectoryError(f"docs_dir not found: {docs_dir}")
    if selection == "all":
        files = sorted(docs_dir.glob("*.txt"))
    else:
        names = [selection] if isinstance(selection, str) else selection
        files = [docs_dir / name for name in names]
        missing = [f.name for f in files if not f.is_file()]
        if missing:
            raise FileNotFoundError(f"Not found in {docs_dir}: {missing}")
    if not files:
        raise FileNotFoundError(f"No .txt files in {docs_dir}")
    return [(f, f.read_text(encoding="utf-8")) for f in files]


def load_prompts(csv_path, id_col="ID", prompt_col="prompt", exclude=None):
    """exclude: optional {column: set of values}; rows whose value is in the set are skipped."""
    exclude = exclude or {}
    if any(isinstance(values, str) for values in exclude.values()):
        raise TypeError("exclude values must be a collection of strings, not a single string")
    csv_path = Path(csv_path)
    if not csv_path.is_file():
        raise FileNotFoundError(f"Prompt CSV not found: {csv_path}")
    with csv_path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        missing = [c for c in (id_col, prompt_col, *exclude) if c not in (reader.fieldnames or [])]
        if missing:
            raise KeyError(f"Missing columns in {csv_path}: {missing}; found {reader.fieldnames}")
        rows = [
            (row[id_col], row[prompt_col])
            for row in reader
            if (row[prompt_col] or "").strip()
            and not any(row[col] in values for col, values in exclude.items())
        ]
    if not rows:
        raise ValueError(f"No prompts in {csv_path}")
    return rows