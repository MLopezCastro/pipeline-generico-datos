import pandas as pd

def validate_df(df: pd.DataFrame, rules: dict, logger) -> None:
    req = rules.get("required_columns", []) or []
    missing = [c for c in req if c not in df.columns]
    if missing:
        msg = f"Faltan columnas requeridas: {missing}"
        logger.error(msg)
        if rules.get("fail_fast", True):
            raise ValueError(msg)

    nonneg = rules.get("non_negative", []) or []
    for c in nonneg:
        if c in df.columns:
            bad = df[pd.to_numeric(df[c], errors="coerce").lt(0)]
            if len(bad) > 0:
                msg = f"Valores negativos en '{c}': {len(bad)} filas"
                logger.error(msg)
                if rules.get("fail_fast", True):
                    raise ValueError(msg)

    uniq = rules.get("unique_subset", []) or []
    if uniq:
        dups = df.duplicated(subset=uniq, keep=False).sum()
        if dups > 0:
            msg = f"Duplicados en subset {uniq}: {dups} filas"
            logger.error(msg)
            if rules.get("fail_fast", True):
                raise ValueError(msg)

    logger.info("Validaciones básicas: OK")
