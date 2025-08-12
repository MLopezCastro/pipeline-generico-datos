# 🧪 Pipeline genérico de datos (Desafío Semana 1)

Pipeline local en **Python** para **limpieza y validación de datos de ventas** (y datasets similares). Es **modular**, corre por **CLI**, usa **logging** estructurado, es **configurable por YAML** y puede guardar en **CSV** o **Parquet**. Incluye además un **plan de estudio** (katas), cheatsheet y troubleshooting para que no dependas de nadie.

---

## 🚀 Qué resuelve

* Lee un archivo de entrada (`CSV` o `Parquet`), aplica transformaciones reales (normalización, nulos, valores positivos, etc.), valida reglas simples y guarda el resultado limpio.
* Cambiás **rutas**, **pasos** y **validaciones** editando `config.yaml` (sin tocar código).
* Logging claro de **inicio/fin** y **antes/después** de cada paso.

---

## 📂 Estructura del proyecto

* `data/input/` → archivos crudos (ej. `ventas_raw.csv`)
* `data/output/` → resultados (ej. `ventas_limpias.csv`)
* `pipeline/`

  * `load.py` → `load_any(path)` (csv/parquet)
  * `save.py` → `save_any(df, path, fmt)`
  * `transform.py` → funciones y `run_transforms(df, cfg_steps, logger)`
  * `validate.py` → `validate_df(df, rules, logger)`
* `utils/`

  * `logger.py` → `get_logger(name, level, log_file)`
  * `config.py` → `load_config(path)`
* `config.yaml` → configuración por defecto (rutas, pasos, validaciones, logging)
* `main.py` → orquestador con `argparse` (CLI)
* `requirements.txt` → dependencias mínimas

> Tip VS Code: si ves `data \ input` en una sola línea, está activo **Explorer: Compact Folders**. Podés desactivarlo en Settings (Ctrl+,) buscando “compact folders”.

---

## ⚙️ Requisitos

* **Python 3.10+**
* **venv** activo
* Dependencias de `requirements.txt`: `pandas`, `Unidecode`, `PyYAML`
  (opcional para Parquet: `pyarrow`)

---

## 🛠️ Setup rápido

1. Crear y activar venv

   * Windows: `python -m venv .venv` y `.\.venv\Scripts\Activate`
   * Linux/Mac: `python3 -m venv .venv` y `source .venv/bin/activate`
2. Instalar deps: `pip install -r requirements.txt`
3. Crear carpetas: `data/input` y `data/output` (y `pipeline`, `utils` con `__init__.py`)
4. CSV de ejemplo en `data/input/ventas_raw.csv` con columnas: `Fecha, Vendedor, Producto, Cantidad, Precio Unitario`

---

## 🧾 Configuración (`config.yaml`)

* `paths.input` / `paths.output` → rutas por defecto.
* `output.format` → `csv` o `parquet`.
* `logging.level` y `logging.file` → nivel y archivo (opcional) del log.
* `steps` → switches para encender/apagar transformaciones y configurar columnas.
* `validations` → columnas requeridas, no-negativos, duplicados por subset, `fail_fast`.

> YAML es **config**, no Python. Respetá **espacios** (no tabs). Booleans: `true/false`.

---

## 🧪 Transformaciones incluidas

* `clean_column_names()` → minúsculas, sin tildes, espacios→guion\_bajo, solo `[a-z0-9_]`
* `drop_nulls()` → elimina filas con nulos
* `remove_empty_names(col=vendedor)` → elimina vendedor vacío/blancos
* `coerce_numeric(columns=[cantidad, precio_unitario])` → a numérico con `errors="coerce"`
* `filter_positive(columns=[cantidad, precio_unitario])` → filtra `> 0`
* `normalize_strings(columns=[producto])` → minúsculas sin tildes, trim

Se orquestan con `run_transforms(df, cfg_steps, logger)` y loguean **filas antes → después**.

---

## ✅ Validaciones

* `required_columns`: deben existir (ej.: `[fecha, vendedor, producto, cantidad, precio_unitario]`)
* `non_negative`: columnas que no pueden ser negativas
* `unique_subset`: subset de columnas sin duplicados
* `fail_fast`: si `true`, rompe al primer incumplimiento

---

## ▶️ Uso (CLI)

* Con defaults de `config.yaml`: `python main.py`
* Con flags:
  `python main.py --input data/input/ventas_raw.csv --output data/output/ventas_limpias.csv --format csv`
  (agregá `--fail-fast` si querés romper en la primera validación fallida)

**Ejemplo de error controlado:**
`python main.py --input data/input/no_existe.csv` → log de error y salida con código 1.

---

## 📝 Logging (formato y ejemplo)

Formato: `YYYY-MM-DD HH:MM:SS | LEVEL | logger_name | message`
Mensajes típicos:

* `=== Inicio del pipeline ===`
* `Cargado data/input/ventas_raw.csv | filas=5 cols=5`
* `clean_column_names: filas 5 -> 5`
* `drop_nulls: filas 5 -> 4`
* `remove_empty_names(vendedor): filas 4 -> 4`
* `filter_positive(['cantidad', 'precio_unitario']): filas 4 -> 2`
* `Validaciones básicas: OK`
* `Guardado data/output/ventas_limpias.csv | filas=2 cols=5`
* `=== Fin del pipeline ===`

> Si ves el error `unsupported format character 'Y'`: en el logger usá `%(asctime)s` en `fmt` y definí el formato de fecha en **`datefmt`**. (Ej.: `datefmt="%Y-%m-%d %H:%M:%S"`).

---

## 🧰 Bonus: Parquet

* Instalá: `pip install pyarrow`
* Cambiá salida por flag o en config: `--format parquet` o `output.format: parquet`
* Ruta de salida puede terminar en `.parquet`

---

## 🧪 Tests (sugerido)

* Agregá `pytest` en `requirements-dev.txt` (`pytest>=7.0`)
* Tests típicos:
  `test_clean_column_names`: columnas → `["fecha","precio_unitario","producto"]`
  `test_remove_empty_names`: elimina `None/""/" "`
  `test_filter_positive`: conserva solo valores `> 0`
* Ejecuta: `pytest -q`

---

## 🤖 CI (sugerido, GitHub Actions)

* Workflow `.github/workflows/ci.yml`:
  checkout → setup-python → instalar deps → correr `pytest`.
* Así validás PRs y pushes automáticamente.

---

## 🧷 Cheatsheet (para no olvidarte)

* venv: `python -m venv .venv` · `.\.venv\Scripts\Activate`
* instalar: `pip install -r requirements.txt`
* correr: `python main.py --input ... --output ...` (o solo `python main.py` con config)
* git: `git add .` · `git commit -m "msg"` · `git push`
* patrón de paso con log: `before=len(df) → df=transform(df) → log(f"{name}: {before} -> {len(df)}")`

---

## 🧠 Cómo aprender (y no depender)

**Dos modos:**

* **Katas (núcleo en 1 archivo)** para memoria muscular y velocidad.
* **Modular (este repo)** para “hacerlo pro” con paquetes, imports, config y CLI.

**Plan 7 días (30–45 min por día):**

1. Núcleo mínimo (logger + load + 1 transformación + save + CLI) hasta que corra.
2. +2 transformaciones (nulos y vendedor vacío) con logs.
3. Positivos + normalización de strings; probar error de input inexistente.
4. Pasar a modular (separar `pipeline/*` y `utils/*`), arreglar imports.
5. `config.yaml` y defaults; apagar/encender un paso y ver logs.
6. `pytest` con 2 tests verdes.
7. Repetición cronometrada: de cero a modular corriendo en <30 min.

**Active recall (autoexamen):**

* ¿Dónde va `%(asctime)s` y dónde `datefmt`?
* ¿Cómo creo carpetas antes de `to_csv`? (`os.makedirs(..., exist_ok=True)`)
* ¿Qué hace `errors="coerce"` en `pd.to_numeric`?
* ¿Cómo defino flags en `argparse` y les doy defaults?
* Núcleo vs modular: ¿cuándo uso cada uno?

---

## 🪪 Snippets (VS Code)

* `pipecore` (núcleo todo-en-uno) para katas: abre *Command Palette* → *Configure User Snippets* → `python.json`, y definí un snippet que inserte logger + load + clean + save + CLI.
* `pmain` (main modular) para este repo: snippet que importe de `pipeline/*` y `utils/*` y pegue el esqueleto con logs por paso.
* `steplog`: bloque `before/after` con `logger.info(...)`.

> Con snippets, escribís `pmain` o `steplog` y Tab, y te olvidas de memorizar.

---

## 🧯 Troubleshooting rápido

* ¿Corrés desde la **raíz** del repo? (donde está `main.py`)
* ¿Tenés el **venv activo**? (se ve `(.venv)` en la terminal)
* ¿Existen `pipeline/__init__.py` y `utils/__init__.py`?
* ¿Está bien la ruta de input? (`data/input/ventas_raw.csv`)
* ¿Logger con `fmt="%(asctime)s | ..."` y `datefmt="%Y-%m-%d %H:%M:%S"`?
* Diagnóstico de imports: `python -c "import pipeline.load as m; print(m.__file__); print([n for n in dir(m) if 'load' in n])"`

---

## 🧰 Variantes comunes

* Cambiar columnas objetivo: editá `steps` en `config.yaml` (`columns: [tu_columna]`).
* Apagar pasos: poné `false` o `enabled: false`.
* Guardar además en Parquet: instalá `pyarrow` y usá `--format parquet`.
* Marcar repo como **Template** en GitHub para reusar en nuevos proyectos.

---

## 🧾 Licencia y créditos

* Uso educativo y práctico. Créditos a vos por la implementación y a la consigna base del desafío. Añadí tu licencia preferida (MIT, Apache-2.0, etc.) en `LICENSE`.

---

**Listo.** Con este README podés comprender, correr, modificar, **aprender** y **defender** tu pipeline. Si querés, te dejo una versión corta para el tope del README y este “super” como `docs/README_PRO.md`.
