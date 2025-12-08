WORKING_DIR: str = "./calculator"

GEMINI_MODEL: str = "gemini-2.5-flash-lite"
MAX_CHARS_TO_READ: int = 10000
MAX_TRIES: int = 25
TIMEOUT_SECS: int = 30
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
