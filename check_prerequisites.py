#!/usr/bin/env python3
"""
Prerequisite checker for math-exam-skills.
Checks for Node.js, Python, MiKTeX, and XeLaTeX.
If any are missing, prints official download links tailored to the detected OS.
"""

import platform
import shutil
import subprocess
import sys

DOWNLOAD_LINKS = {
    "Windows": {
        "nodejs": "https://nodejs.org/en/download (Windows Installer .msi)",
        "python": "https://www.python.org/downloads/windows/ (or Microsoft Store)",
        "miktex": "https://miktex.org/download (Basic MiKTeX Installer for Windows)",
        "xelatex": "Included with MiKTeX: https://miktex.org/download (or TeX Live: https://tug.org/texlive/windows.html)",
    },
    "Darwin": {
        "nodejs": "https://nodejs.org/en/download (macOS Installer .pkg, or `brew install node`)",
        "python": "https://www.python.org/downloads/macos/ (or `brew install python`)",
        "miktex": "https://miktex.org/download (MiKTeX for macOS .dmg)",
        "xelatex": "Included with MiKTeX: https://miktex.org/download (or MacTeX: https://tug.org/mactex/)",
    },
    "Linux": {
        "nodejs": "https://nodejs.org/en/download (Linux Binaries, or via your distro package manager / nvm)",
        "python": "https://www.python.org/downloads/source/ (or `sudo apt install python3` / `dnf install python3`)",
        "miktex": "https://miktex.org/howto/install-miktex-unx (MiKTeX for Linux: Ubuntu/Debian/Fedora)",
        "xelatex": "Included with MiKTeX (https://miktex.org/howto/install-miktex-unx) or TeX Live (`sudo apt install texlive-xetex`)",
    },
}


def get_version(cmd):
    try:
        res = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            timeout=10,
        )
        first_line = res.stdout.strip().splitlines()[0] if res.stdout.strip() else "installed"
        return first_line
    except Exception:
        return None


def main():
    os_name = platform.system()
    os_release = platform.release()
    arch = platform.machine()
    links = DOWNLOAD_LINKS.get(os_name, DOWNLOAD_LINKS["Linux"])

    print(f"Detected OS: {os_name} {os_release} ({arch})")
    print("-" * 55)

    checks = [
        ("nodejs", ["node", "--version"], ["node"]),
        ("python", [sys.executable, "--version"], ["python3", "python"]),
        ("miktex", ["miktex", "--version"], ["miktex", "initexmf", "miktex-console"]),
        ("xelatex", ["xelatex", "--version"], ["xelatex"]),
    ]

    missing = []
    for name, ver_cmd, bins in checks:
        found = any(shutil.which(b) is not None for b in bins)
        if found:
            version = get_version(ver_cmd) or "installed"
            print(f"[OK]      {name:<10} -> {version}")
        else:
            print(f"[MISSING] {name:<10}")
            missing.append(name)

    print("-" * 55)
    if not missing:
        print("All prerequisites are installed. Ready to proceed!")
        sys.exit(0)

    print(f"Missing {len(missing)} prerequisite(s). Please install them for {os_name}:")
    for item in missing:
        print(f"  - {item}: {links[item]}")
    sys.exit(1)


if __name__ == "__main__":
    main()
