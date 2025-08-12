import argparse, sys
from utils.config import load_config
from utils.logger import get_logger
from pipeline.load import load_any
from pipeline.save import save_any
from pipeline.transform import run_transforms
from pipeline.validate import validate_df

def main():
    cfg = load_config()

    parser = argparse.ArgumentParser(description="Pipeline genérico de limpieza y validación")
    parser.add_argument("--input",  default=cfg["paths"]["input"])
    parser.add_argument("--output", default=cfg["paths"]["output"])
    parser.add_argument("--format", default=cfg["output"]["format"], choices=["csv","parquet"])
    parser.add_argument("--fail-fast", action="store_true")
    args = parser.parse_args()

    logger = get_logger("pipeline", level=cfg["logging"]["level"], log_file=cfg["logging"]["file"])

    try:
        logger.info("=== Inicio del pipeline ===")
        df = load_any(args.input)
        df = run_transforms(df, cfg_steps=cfg["steps"], logger=logger)
        if args.fail_fast:
            cfg["validations"]["fail_fast"] = True
        validate_df(df, cfg["validations"], logger)
        save_any(df, args.output, fmt=args.format)
        logger.info("=== Fin del pipeline ===")
    except FileNotFoundError as e:
        logger.error(f"No se pudo ejecutar: {e}"); sys.exit(1)
    except Exception:
        logger.exception("Fallo inesperado"); sys.exit(2)

if __name__ == "__main__":
    main()
