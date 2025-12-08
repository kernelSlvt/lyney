import subprocess
from pathlib import Path

from google.genai import types

from config import BINARY_ALLOWLIST, BINARY_BLOCKLIST, TIMEOUT_SECS
from functions.utils import looks_like_file_path, validate_path


def run_command(working_dir: str, commands: list[str]) -> str:
  abs_wrk_dir: Path = Path(working_dir).resolve()

  binary_name: str = commands[0]
  if binary_name not in BINARY_ALLOWLIST:
    return f'Error: Command "{binary_name}" is not allowed.'
  for cmd in commands:
    if cmd in BINARY_BLOCKLIST:
      return f'Error: Command "{cmd}" is blocked.'

  # checking for valid paths in any of the commands
  for arg in commands[1:]:
    if looks_like_file_path(arg):
      validation: Path | None = validate_path(working_dir, arg)
      if not validation:
        return f'Error: Cannot execute command with path "{arg}" as it is outside the permitted working directory.'

  try:
    result: subprocess.CompletedProcess[str] = subprocess.run(
      commands,
      capture_output=True,
      text=True,
      timeout=TIMEOUT_SECS,
      cwd=str(abs_wrk_dir),
    )
    output: list[str] = []
    if result.stdout:
      output.append(f"STDOUT: \n{result.stdout}")
    if result.stderr:
      output.append(f"STDERR: \n{result.stderr}")

    if result.returncode != 0:
      output.append(f"Process exited with code: {result.returncode}")

    return "\n".join(output) if output else "No output produced."
  except subprocess.TimeoutExpired:
    return f"Error: Execution timed out after {TIMEOUT_SECS} seconds."
  except Exception as e:
    return f"Error: executing the command: {e}"


schema_run_cmd: types.FunctionDeclaration = types.FunctionDeclaration(
  name="run_command",
  description="Executes a list of commands within the working directory and returns the output.",
  parameters=types.Schema(
    type=types.Type.OBJECT,
    properties={
      "commands": types.Schema(
        type=types.Type.ARRAY,
        items=types.Schema(
          type=types.Type.STRING,
          description="A single command argument (binary name, flag, file path, etc.)",
        ),
        description="List of command arguments. First element must be an allowed binary, followed by flags and file paths.",
      ),
    },
    required=["commands"],
  ),
)
