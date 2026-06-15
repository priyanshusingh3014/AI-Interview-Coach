"""Project-local Python path bootstrap."""

from pathlib import Path
import sys


def _venv_matches_current_python(venv_dir):
    config_path = venv_dir / "pyvenv.cfg"
    if not config_path.exists():
        return True

    for line in config_path.read_text(encoding="utf-8").splitlines():
        if line.lower().startswith("version"):
            _, version = line.split("=", 1)
            parts = version.strip().split(".")
            if len(parts) >= 2:
                return (int(parts[0]), int(parts[1])) == sys.version_info[:2]
    return True


def add_local_venv_site_packages():
    """Make local venv packages visible when Django is launched globally."""
    base_dir = Path(__file__).resolve().parent.parent

    for name in ("venv", ".venv"):
        venv_dir = base_dir / name
        if not _venv_matches_current_python(venv_dir):
            continue

        candidates = [
            venv_dir / "Lib" / "site-packages",
            venv_dir / "lib" / f"python{sys.version_info.major}.{sys.version_info.minor}" / "site-packages",
        ]

        for site_packages in candidates:
            if site_packages.exists():
                path = str(site_packages)
                if path not in sys.path:
                    sys.path.insert(0, path)
                return path

    return None
