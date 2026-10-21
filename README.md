# Pakky

A small, Portage-inspired package manager planned for Linux From Scratch and MLFS.

**Status:** planning and repository scaffolding. Package installation, dependency
resolution, builds, and system updates are not implemented yet.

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
