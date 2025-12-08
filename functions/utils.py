from pathlib import Path
from typing import Any

from config import LANGUAGE_REGISTRY


def validate_path(working_dir: str, file_path: str) -> Path | None:
  """
  validates that a file path is within the workng_dir
  return (abs_wrk_dir, full_path) if valid else None
  """
  abs_wrk_dir: Path = Path(working_dir).resolve()
  full_path: Path = (abs_wrk_dir / file_path).resolve()

  try:
    # check if path in wrk_dir
    full_path.relative_to(abs_wrk_dir)
    return full_path
  except ValueError:
    return None


def looks_like_file_path(arg: str) -> bool:
  # ignor flags
  if arg.startswith("-"):
    return False

  # skip abs path too, validate_path will check that
  if arg.startswith("/"):
    return False

  if "/" in arg or "." in arg.split("/")[-1]:
    return True

  return False


def detect_language(file_path: str) -> str | None:
  """
  detects the language from file path based on extension
  reuturn lang name or None
  """

  path: Path = Path(file_path)
  ext: str = path.suffix.lower()

  for lang, config in LANGUAGE_REGISTRY.items():
    if ext in config.get("extensions", []):
      return lang

  return None


def get_lang_command(lang: str, cmd_type: str, **kwargs) -> list[str] | None:
  """
  return cmd template for a lang and cmd type with var subs
  lang: language name
  cmd_type: type of cmd ("run", "test", "format")

  return cmd list with var subs or None if not found
  """

  if lang not in LANGUAGE_REGISTRY:
    return None

  lang_config: dict[str, Any] = LANGUAGE_REGISTRY[lang]
  if cmd_type not in lang_config:
    return None

  cmd_template: Any = lang_config[cmd_type]

  # js formatting the string
  # ex: ["python3", "{file}"], file="script.py" -> ["python3", "script.py"]
  if isinstance(cmd_template, list):
    return [
      arg.format(**kwargs) if isinstance(arg, str) else str(arg) for arg in cmd_template
    ]
  return None
