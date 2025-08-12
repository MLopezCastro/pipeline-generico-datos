from pathlib import Path
import yaml

_DEFAULT = {
    "paths": {"input": "data/input/ventas_raw.csv", "output": "data/output/ventas_limpias.csv"},
    "output": {"format": "csv"},
    "logging": {"level": "INFO", "file": None},
    "steps": {},
    "validations": {"required_columns": [], "non_negative": [], "unique_subset": [], "fail_fast": True},
}

def load_config(path: str | Path = "config.yaml") -> dict:
    p = Path(path)
    if not p.exists():
        return _DEFAULT
    with p.open("r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    out = {**_DEFAULT, **data}
    for k in ["paths", "output", "logging", "steps", "validations"]:
        out[k] = {**_DEFAULT.get(k, {}), **(data.get(k, {}) or {})}
    return out
