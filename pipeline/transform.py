import re
import pandas as pd
from unidecode import unidecode

def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = [
        re.sub(r"[^0-9a-zA-Z_]", "", unidecode(str(c)).strip().replace(" ", "_")).lower()
        for c in df.columns
    ]
    return df

def drop_nulls(df: pd.DataFrame) -> pd.DataFrame:
    return df.dropna(how="any")

def remove_empty_names(df: pd.DataFrame, column: str = "vendedor") -> pd.DataFrame:
    df = df.copy()
    if column not in df.columns:
        return df
    mask = df[column].notna() & df[column].astype(str).str.strip().ne("")
    return df[mask]

def coerce_numeric(df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    df = df.copy()
    for c in columns:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce")
    return df

def filter_positive(df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    df = df.copy()
    for c in columns:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce")
            df = df[df[c] > 0]
    return df

def normalize_strings(df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    df = df.copy()
    for c in columns:
        if c in df.columns:
            df[c] = df[c].astype(str).map(lambda x: unidecode(x).lower().strip() if pd.notna(x) else x)
    return df

def run_transforms(df: pd.DataFrame, cfg_steps: dict, logger) -> pd.DataFrame:
    def log_step(name, before, after): logger.info(f"{name}: filas {before} -> {after}")

    if cfg_steps.get("clean_column_names", False):
        b=len(df); df=clean_column_names(df); log_step("clean_column_names", b, len(df))
    if cfg_steps.get("drop_nulls", False):
        b=len(df); df=drop_nulls(df); log_step("drop_nulls", b, len(df))

    rem = cfg_steps.get("remove_empty_names", {})
    if isinstance(rem, dict) and rem.get("enabled", False):
        col = rem.get("column", "vendedor")
        b=len(df); df=remove_empty_names(df, col); log_step(f"remove_empty_names({col})", b, len(df))

    coer = cfg_steps.get("coerce_numeric", {})
    if isinstance(coer, dict) and coer.get("enabled", False):
        cols = coer.get("columns", [])
        b=len(df); df=coerce_numeric(df, cols); log_step(f"coerce_numeric({cols})", b, len(df))

    fpos = cfg_steps.get("filter_positive", {})
    if isinstance(fpos, dict) and fpos.get("enabled", False):
        cols = fpos.get("columns", [])
        b=len(df); df=filter_positive(df, cols); log_step(f"filter_positive({cols})", b, len(df))

    norm = cfg_steps.get("normalize_strings", {})
    if isinstance(norm, dict) and norm.get("enabled", False):
        cols = norm.get("columns", [])
        b=len(df); df=normalize_strings(df, cols); log_step(f"normalize_strings({cols})", b, len(df))

    return df
