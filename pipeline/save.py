import os
import pandas as pd
from utils.logger import get_logger

logger = get_logger(__name__)

def _ensure_dir(path: str):
    d = os.path.dirname(path)
    if d and not os.path.exists(d):
        os.makedirs(d, exist_ok=True)

def save_any(df: pd.DataFrame, path: str, fmt: str = "csv"):
    fmt = (fmt or "csv").lower()
    _ensure_dir(path)
    if fmt == "csv" or path.lower().endswith(".csv"):
        df.to_csv(path, index=False)
    elif fmt == "parquet" or path.lower().endswith(".parquet"):
        try:
            df.to_parquet(path, index=False)  # requiere pyarrow
        except Exception as e:
            logger.error("Para Parquet instalá 'pyarrow' (pip install pyarrow)")
            raise e
    else:
        raise ValueError(f"Formato de salida no soportado: {fmt}")
    logger.info(f"Guardado {path} | filas={len(df)} cols={df.shape[1]}")
