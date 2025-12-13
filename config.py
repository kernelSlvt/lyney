from typing import Any

WORKING_DIR: str = "./calculator"

GEMINI_MODEL: str = "gemini-2.5-flash-lite"
MAX_CHARS_TO_READ: int = 10000
MAX_TRIES: int = 25
TIMEOUT_SECS: int = 30

TITLE: str = """
  █ ▄   ▄ ▄▄▄▄  ▗▞▀▚▖▄   ▄
  █ █   █ █   █ ▐▛▀▀▘█   █
  █  ▀▀▀█ █   █ ▝▚▄▄▖ ▀▀▀█
  █ ▄   █            ▄   █
    ▀▀▀              ▀▀▀
"""

HEADER: str = f"""
 ai codihhn agent, so that you can goon rather than code
 Model: {GEMINI_MODEL}
 WARNING: wip tool. proceed with caution. only use for testing.
"""

BINARY_ALLOWLIST: list[str] = [
  "python3",
  "node",
  "npm",
  "pnpm",
  "yarn",
  "go",
  "cargo",
  "pytest",
  "uv",
  "bash",
]
BINARY_BLOCKLIST: list[str] = [
  "rm",
  "mv",
  "dd",
  "shutdown",
  "reboot",
  "useradd",
  "chown",
  "chmod",
  "cp",
  "wget",
  "curl",
]

LANGUAGE_REGISTRY: dict[str, dict[str, Any]] = {
  "python": {
    "extensions": [".py", ".pyw"],
    "run": ["python3", "{file}"],
    "format": ["black", "."],
    "lint": ["pylint", "{file}"],
    "test": ["pytest"],
    "package_manager": "uv",
  },
  "javascript": {
    "extensions": [".js", ".mjs"],
    "run": ["node", "{file}"],
    "format": ["prettier", "--write", "."],
    "lint": ["eslint", "."],
    "test": ["npm", "test"],
    "package_manager": "npm",
  },
  "typescript": {
    "extensions": [".ts", ".tsx"],
    "run": ["tsx", "{file}"],
    "format": ["prettier", "--write", "."],
    "lint": ["eslint", "."],
    "test": ["npm", "test"],
    "package_manager": "npm",
    "compile": ["tsc"],
  },
  "go": {
    "extensions": [".go"],
    "run": ["go", "run", "{file}"],
    "format": ["gofmt", "-w", "."],
    "lint": ["golangci-lint", "run"],
    "test": ["go", "test", "./..."],
    "build": ["go", "build"],
    "package_manager": "go",
  },
  "rust": {
    "extensions": [".rs"],
    "run": ["cargo", "run"],
    "format": ["cargo", "fmt"],
    "lint": ["cargo", "clippy"],
    "test": ["cargo", "test"],
    "build": ["cargo", "build"],
    "package_manager": "cargo",
  },
  "java": {
    "extensions": [".java"],
    "compile": ["javac", "{file}"],
    "run": ["java", "{class}"],
    "format": ["google-java-format", "-r", "."],
    "test": ["mvn", "test"],  # or gradle
    "package_manager": "maven",  # or gradle
  },
  # need to revise c/cpp part, but for now its alright
  "c": {
    "extensions": [".c"],
    "compile": ["gcc", "-o", "{output}", "{file}"],
    "run": ["./{output}"],
  },
  "cpp": {
    "extensions": [".cpp", ".cc", ".cxx"],
    "compile": ["g++", "-o", "{output}", "{file}"],
    "run": ["./{output}"],
  },
}
