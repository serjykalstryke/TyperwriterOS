# TypewriterOS

**A dedicated operating system for the art of writing.**

TypewriterOS is a distraction-free writing operating system
developed by Nord Software.

It transforms a compatible computer into a dedicated digital
writing appliance, combining the creative capabilities of
Nord Write with an operating environment designed around
sustained concentration.

Rather than providing another application alongside the
distractions of a conventional desktop, TypewriterOS makes
writing the primary purpose of the computer.

## Download

### TypewriterOS 0.4.2 — Nord Foundation 0.1

[Download TypewriterOS AMD64 ISO](https://github.com/serjykalstryke/TypewriterOS/releases/download/v0.4.2/TypewriterOS-0.4.2-visual1-amd64.iso)

[Release notes](https://github.com/serjykalstryke/TypewriterOS/releases/tag/v0.4.2) |
[SHA-256 checksums](https://github.com/serjykalstryke/TypewriterOS/releases/download/v0.4.2/SHA256SUMS)

The current image targets AMD64 computers with UEFI boot support.

Installation and writing functionality have been validated
on physical hardware. Broad hardware compatibility is not
yet guaranteed.

This is a development preview.

## Philosophy

TypewriterOS draws inspiration from the relationship between
a writer and a dedicated writing instrument.

A traditional typewriter does not compete for the author's
attention. TypewriterOS seeks to preserve that quality while
providing the advantages of modern digital writing software.

Its guiding principles are:

- Writing without unnecessary distractions.
- Local-first document storage.
- Rich creative tools without unrelated desktop functionality.
- Immediate access to the writing environment.
- A tactile and approachable graphical interface.
- User ownership of creative work.
- Optional connectivity rather than mandatory online services.

TypewriterOS does not require a cloud account or internet
connection for ordinary writing.

## Writing environment

TypewriterOS uses Nord Write as its primary application.

The writing environment provides:

- Native visual manuscript editing.
- Projects and configurable writing modules.
- Novel, poetry and other writing presets.
- Manuscript and reference material organization.
- Text formatting and paragraph styles.
- Local autosave and revision history.
- Document import and export.
- Project personalization.
- Optional Nord Cloud synchronization.

The system opens directly into its dedicated writing environment.

Essential system controls remain available without introducing
an unrestricted general-purpose desktop workflow.

Nord Write is independently maintained in the
[Nord Write repository](https://github.com/serjykalstryke/NordWrite).

## Trying TypewriterOS

Write the downloaded ISO to a spare USB drive using a suitable
disk-image writing utility.

Writing the image will overwrite the contents of that USB drive.

Boot the computer from the USB drive and select the available
live-session option to try the writing environment without
installing the operating system.

Export any writing you wish to preserve to separate accessible
storage before ending a temporary live session.

### Installation

**Installing TypewriterOS erases the selected destination drive.**

Back up all existing files before proceeding with installation.

The installed system is intended to boot directly into Nord Write
using its configured local writing account.

The current preview is not intended to replace an existing
production system without appropriate backups.

## Nord SoftGlass

TypewriterOS shares the Nord SoftGlass design language with
NordOS and other Nord Software applications.

Its interface emphasizes calm paper surfaces, tactile translucent
controls, restrained illumination and discoverable writing tools.

Boreal, Arctic and Tundra form the shared Nord theme families,
with light and dark appearances.

The writing itself remains the center of the experience.

## Relationship to NordOS

TypewriterOS is a dedicated appliance operating system within
the Nord Software ecosystem.

It serves as a focused implementation and development environment
for NordOS architectural principles.

Where NordOS aims to provide a universal computing environment,
TypewriterOS concentrates on a single coherent workflow.

The system shares important Nord Software infrastructure:

- Nord Toolkit.
- Nord Compositor.
- Nord User API integration.
- Native application identities.
- Authorized document exports.
- Shared appearance and interaction principles.

The current implementation uses Debian/Linux infrastructure
and transitional Cutefish compatibility packages.

These are implementation foundations, not permanent definitions
of the TypewriterOS platform.

Future development will increasingly adopt the native NordOS
distribution, package management and system architecture.

## Nord Cloud

Nord Cloud is the intended shared account and online service
infrastructure of Nord Software.

Its initial proof of concept connects TypewriterOS and the
standalone Nord Write desktop application through optional
account-based document synchronization.

A writer should be able to continue working on the same
document from either environment.

The current reference implementation supports privately
deployed cloud services. A public managed Nord Cloud service
is not included in this release.

Cloud identity is independent of the local operating-system
account.

Writing remains available offline, and synchronization does
not replace independent document backups.

Future Nord Cloud services may extend beyond writing into
general storage, media streaming and other account-based
capabilities.

## Source responsibilities

TypewriterOS owns its operating-system composition, appliance
configuration and distribution tooling.

It does not maintain an independent fork of the Nord Write editor.

| Source area | Responsibility |
| --- | --- |
| components/nord-write | Pinned Nord Write source dependency |
| profiles/ | TypewriterOS-specific product configuration |
| distribution/ | Package preparation, dependency retrieval and image construction |
| overlay/ | Appliance filesystem and system configuration |
| system/ | Operating-system and platform integration |
| docs/ | Architecture and development documentation |

Application development belongs primarily in Nord Write.
TypewriterOS integrates selected application revisions into
a reproducible operating-system composition.

## Building from source

The current distribution tooling targets an isolated Debian 13
AMD64 build environment.

Clone the repository and its pinned application dependency:

    git clone --recurse-submodules https://github.com/serjykalstryke/TypewriterOS.git
    cd TypewriterOS

For an existing checkout, initialize the pinned submodule:

    git submodule update --init --recursive

Retrieve the versioned binary dependencies:

    ./distribution/fetch-inputs

Dependency URLs and checksums are recorded in:

    distribution/release-inputs.tsv
    distribution/inputs.sha256

Stage the required pinned Python runtime and remaining build
dependencies according to the application packaging requirements.

The application package builder consumes the pinned Nord Write
source and TypewriterOS product profile:

    python3 distribution/build-nord-packages

The distribution image is assembled using:

    sudo ./distribution/build

Run image construction inside an appropriate isolated build
environment.

The image builder requires the matching compiler and toolkit
SDK, Python runtime, Debian packaging tools, debootstrap,
GRUB EFI tooling, xorriso, squashfs-tools, dosfstools, mtools
and rsync.

The released system uses pinned native Nord components alongside
transitional compatibility dependencies. Do not substitute newer
SDK packages without validating the resulting system composition.

## Development status

TypewriterOS 0.4.2 represents the first consolidated
Nord Foundation 0.1 appliance milestone.

The release includes:

- Native visual manuscript editing enabled by default.
- Nord SoftGlass styling.
- Lora typography.
- Nord Toolkit integration.
- Nord Compositor integration.
- Nord User API integration.
- Authorized document exports.
- Hardware-validated installation and functionality.

Future development includes:

- Continued Nord Write application improvements.
- Deeper integration with the native NordOS architecture.
- Native Nord package management and update infrastructure.
- Reduced reliance on transitional Cutefish and Debian components.
- Expanded hardware validation.
- Improved Nord Cloud integration.
- Continued refinement of the dedicated writing experience.

## Related projects

- [NordOS](https://github.com/serjykalstryke/NordOS)
- [Nord Write](https://github.com/serjykalstryke/NordWrite)
- [Nord Toolkit](https://github.com/serjykalstryke/NordToolkit)
- [Nord Compositor](https://github.com/serjykalstryke/NordCompositor)

## Historical documentation

Earlier documentation records the development of the original
WebKit-based writing appliance and subsequent native previews.

- [Original ISO preview](docs/ISO_PREVIEW.md)
- [Earlier native writing preview](docs/NATIVE_PREVIEW.md)
- [System architecture notes](docs/SYSTEM_ARCHITECTURE.md)
- [Filesystem architecture](docs/FILESYSTEM.md)

These documents preserve development history and may describe
superseded implementations or release-specific instructions.

## License

See [LICENSE](LICENSE) for licensing terms.

Bundled applications and third-party system components retain
their respective licenses and attribution requirements.
