# Initial design

This is a working outline, not an implemented specification.

## Components

Keep these responsibilities separate without creating a large module tree yet:

| Component | Responsibility |
| --- | --- |
| Repository reader | Read recipes, sources, checksums, and package metadata |
| Planner | Resolve dependencies, conflicts, build order, and required rebuilds |
| Builder | Build and test in isolation, then create a package archive |
| Package database | Record versions, build settings, dependencies, and owned files |
| Installer | Validate archives and install into a selected target root |
| Deployment manager | Prepare and validate updates and retain a recovery path |

Source builds and future binary downloads should feed the same installer.

## Dependencies

Each recipe should distinguish:

- Build tools executed on the build machine.
- Target headers and libraries used during compilation.
- Runtime libraries, interpreters, and required data.
- Helpers used during installation.
- Extra tools used by enabled tests.

Record version constraints, optional features, conflicts, and architecture/ABI
requirements. Keep 32-bit and 64-bit library requirements separate.

Track reverse dependencies so library changes can schedule affected rebuilds.
Inspect built binaries as an additional check; this does not replace declared
dependencies.

## Essential system updates

Plan the complete transaction before changing a system. Build packages into
staging directories, check file conflicts, preserve configuration changes, and
validate the resulting dependency set.

Protect the base system from accidental removal. Toolchain, libc, init, kernel,
and bootloader updates need explicit policies and recovery checks.

Staging files alone does not make an update atomic or guarantee a bootable
system. A separate prepared root with the previous bootable root retained is
the proposed approach. Storage layout, boot selection, and stateful-data
rollback must be defined before implementing core updates.

Track the initial LFS/MLFS installation through package manifests. Do not guess
file ownership when adopting an existing system.

## Bootstrap and future host dependencies

| Stage | Tools | Role |
| --- | --- | --- |
| Core bootstrap | GNU Make, Python 3.11+ with `sqlite3` | Setup entry point, planned TOML recipe parser and package database |
| Source downloads | wget, wget2, or curl, plus a CA certificate bundle | One HTTPS downloader is sufficient. The checker detects available commands. |
| Interactive setup | Python `curses` linked against ncurses, terminal info | The text checker remains available on minimal or headless systems. |
| Recipe-specific builds | CMake, Ninja, Meson | Declare tools in each recipe. Meson uses Ninja for the planned backend. |
| Database inspection | `sqlite3` CLI | Optional tool for troubleshooting. Python can open the database directly. |
| Source build environment | Bash, coreutils, GNU tar, gzip, xz, bzip2, zstd, patch, GCC, binutils, libc headers | Provide the shell, archive support, patching, and toolchain required by the chosen recipes and profile. |
| Additional recipe tools | pkg-config or pkgconf, Autoconf, Automake, Libtool, Git, language toolchains | Pull in only where recipes need them. Keep 32-bit libraries and headers explicit in MLFS recipes. |
| Signed repository metadata | GnuPG or another selected signature verifier | Define the trusted keys and verification flow before enabling repository updates. |
| Isolated builds | Linux namespaces with util-linux `unshare`, or another selected backend | Build away from the live filesystem and stage results before installation. |
| Deployment and recovery | Profile-specific init, kernel, bootloader, and filesystem tools | Keep these requirements specific to the target root and its recovery method. |

The menu reports tool availability. Minimum versions beyond Python and
feature checks belong to the recipe or profile that needs them.

## Open decisions

Before implementation, define:

1. The first supported MLFS profile and its base package set.
2. A minimal recipe schema and package archive format.
3. Database records for files, dependencies, ABIs, and build settings.
4. The build environment and controlled installation privileges.
5. Deployment, recovery, and validation rules.

Start implementation with reading metadata and displaying a dependency plan.
