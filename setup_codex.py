"""Install Inkbook in a virtual environment and register its local Codex MCP server."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import venv


def main():
    root = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vault", type=Path,
                        default=Path(os.environ.get("INKBOOK_VAULT") or root / "notebooks"))
    parser.add_argument("--venv", type=Path, default=root / ".venv")
    args = parser.parse_args()
    env = args.venv.expanduser().resolve()
    if sys.version_info < (3, 10):
        parser.error("Python 3.10 or newer is required")
    if not (env / "pyvenv.cfg").is_file():
        if env.exists() and any(env.iterdir()):
            parser.error("--venv must be a virtual environment or an empty directory")
        venv.EnvBuilder(with_pip=True).create(env)
    python = env / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    subprocess.run([str(python), "-m", "pip", "install", "-r", str(root / "requirements.txt")], check=True)
    subprocess.run([str(python), "-X", "utf8", str(root / "notebook.py"),
                    "--vault", str(args.vault.expanduser().resolve()),
                    "connect", "--client", "codex"], check=True)


if __name__ == "__main__":
    main()
