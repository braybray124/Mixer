"""Display the prerequisites for bringing up Pakky on an LFS/MLFS host."""

import argparse
import os
import shutil
import sys


def module_available(name):
    try:
        __import__(name)
    except ImportError:
        return False
    return True


def dependency_rows():
    downloader = next(
        (name for name in ("wget", "wget2", "curl") if shutil.which(name)), None
    )
    rows = [
        ("Core", "GNU Make", "ready", "Runs this setup."),
        ("Core", "Python 3.11+", "ready" if sys.version_info >= (3, 11) else "missing",
         "Runs setup and supports TOML recipes through tomllib."),
        ("Core", "Python sqlite3", "ready" if module_available("sqlite3") else "missing",
         "Planned installed-package database."),
        ("Core", "wget / wget2 / curl", downloader or "missing",
         "Install any one for planned source downloads."),
        ("Menu", "Python curses / ncurses",
         "ready" if module_available("curses") else "missing",
         "Interactive menu. The text check works without it."),
    ]
    for command, purpose in (
        ("cmake", "Configures recipes that use CMake."),
        ("ninja", "Builds Meson recipes and CMake recipes using the Ninja backend."),
        ("meson", "Configures recipes that use Meson."),
        ("sqlite3", "Optional command-line inspection of the SQLite database."),
    ):
        rows.append(("Optional", command, "ready" if shutil.which(command) else "missing", purpose))
    return rows


def show_menu(screen, rows):
    import curses

    entries = [
        "Pakky setup",
        "Up/Down or Page Up/Page Down to scroll | Enter or Q to exit",
        "",
        *(line for group, name, status, purpose in rows
          for line in (f"[{group}] {name}  ({status})", f"    {purpose}", "")),
        "Setup checks prerequisites only. See docs/design.md for the dependency plan.",
    ]
    top = 0
    while True:
        height, width = screen.getmaxyx()
        page = max(1, height - 1)
        limit = max(0, len(entries) - page)
        top = min(top, limit)
        screen.erase()
        if height > 1 and width > 1:
            for row, line in enumerate(entries[top:top + page]):
                screen.addnstr(row, 0, line, width - 1)
        screen.refresh()
        key = screen.getch()
        if key in (ord("q"), ord("Q"), 10, 13, curses.KEY_ENTER):
            return
        step = {
            curses.KEY_UP: -1, curses.KEY_DOWN: 1,
            curses.KEY_PPAGE: -page, curses.KEY_NPAGE: page,
        }.get(key, 0)
        top = max(0, min(limit, top + step))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Print a plain-text report.")
    args = parser.parse_args()
    rows = dependency_rows()

    if (not args.check and sys.stdin.isatty() and sys.stdout.isatty()
            and os.environ.get("TERM", "dumb") != "dumb"
            and module_available("curses")):
        import curses

        try:
            curses.wrapper(show_menu, rows)
        except curses.error:
            pass

    print("Pakky bootstrap dependencies")
    for group, name, status, purpose in rows:
        print(f"[{group}] {name}: {status}. {purpose}")
    return int(any(group == "Core" and status == "missing" for group, _, status, _ in rows))


if __name__ == "__main__":
    sys.exit(main())
