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

## Starting choices and open decisions

Earlier notes proposed Python, TOML recipes, and wget2 for downloads. These
remain starting points; this scaffold adds no runtime requirements yet.

Before implementation, define:

1. The first supported MLFS profile and its base package set.
2. A minimal recipe schema and package archive format.
3. Database records for files, dependencies, ABIs, and build settings.
4. The build environment and controlled installation privileges.
5. Deployment, recovery, and validation rules.

Start implementation with reading metadata and displaying a dependency plan.
