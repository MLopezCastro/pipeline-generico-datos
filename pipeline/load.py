import os
import pandas as pd
from utils.logger import get_logger

logger = get_logger(__name__)

def load_any(path: str) -> pd.DataFrame:
    if not os.path.exists(path):
        logger.error(f"No existe el archivo: {path}")
        raise FileNotFoundError(path)
    if path.lower().endswith(".csv"):
        df = pd.read_csv(path)
    elif path.lower().endswith(".parquet"):
        try:
            df = pd.read_parquet(path)
        except Exception as e:
            logger.error("Para Parquet instalá 'pyarrow' (pip install pyarrow)")
            raise e
    else:
        raise ValueError(f"Formato no soportado: {path}")
    logger.info(f"Cargado {path} | filas={len(df)} cols={df.shape[1]}")
    return df
