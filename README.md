# Pakky

A small, Portage-inspired package manager planned for Linux From Scratch and MLFS.

**Status:** bootstrap dependency checker and design notes. Package installation,
dependency resolution, source builds, and system updates are planned.

## Check your build host

Run `make` or `make install` from this directory to open the ncurses
dependency menu. Setup checks the host and reports missing tools. Pakky's
installer is still planned, so these commands leave the host unchanged.

Use `make check-deps` for plain-text output. It returns a nonzero status if a
core prerequisite is missing. Setup also uses text output when the terminal
or Python's curses module is unavailable.

## Project layout

| Path | Purpose |
| --- | --- |
| [src/](src/) | Future package-manager implementation |
| [recipes/](recipes/) | Package descriptions and build instructions |
| [config/](config/) | Future user configuration examples |
| [profiles/](profiles/) | Supported system defaults and package sets |
| [docs/](docs/design.md) | Design notes and open decisions |
| [tests/](tests/) | Future tests and fixtures |

## Initial goals

- Build packages from source using readable recipes.
- Track dependencies, installed packages, and file ownership.
- Support the 64-bit and 32-bit requirements of an MLFS system.
- Plan complete updates and preserve a recovery path for essential packages.
- Allow matching binary packages later through the same installation format.

Start with one supported LFS/MLFS profile. Broader distribution support and
extensions are future ideas, outside the first version.

See [the design notes](docs/design.md) for the proposed components and next steps.

## License

See [LICENSE](LICENSE) for the GNU General Public License, version 3.
