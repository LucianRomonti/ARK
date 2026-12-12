# ARK — Storage Format Specification

Version: 0.1
Status: Draft

## 1. Purpose

This document defines the physical and logical storage organization of ARK distributions.

The storage architecture shall prioritize:

- Independent knowledge accessibility.
- Hardware compatibility.
- Data integrity.
- Long-term preservation.
- Ease of replication.
- Recovery from partial system failure.

The knowledge repository shall remain independent of the operating environment.

## 2. Capacity profiles

ARK shall support multiple distribution capacities.

### ARK Essential

Target capacity: 16 GB.

- Immediate survival knowledge.
- Selected sustainable survival knowledge.
- Essential educational resources.
- Basic navigation interface.
- Compact operating environment where capacity permits.
- No mandatory AI subsystem.

### ARK Compact

Target capacity: 32 GB.

- All essential knowledge.
- Expanded survival and reconstruction resources.
- Offline search.
- Standalone operating environment.
- Optional lightweight AI model where capacity permits.

### ARK Standard

Target capacity: 128 GB.

- Comprehensive survival knowledge.
- Technological reconstruction resources.
- Scientific and educational libraries.
- Standalone operating environment.
- Offline search.
- Optional AI models.
- Build and recovery resources.

### ARK Extended

Target capacity: 256 GB or greater.

- Expanded scientific and technical libraries.
- Additional languages.
- Extended offline encyclopedias.
- Additional AI models.
- Multimedia educational resources.
- Expanded software and reconstruction resources.

All capacity profiles shall preserve the same fundamental directory organization and metadata conventions.

## 3. Partition table

The initial x86-64 distribution shall use a GUID Partition Table (GPT).

GPT shall provide:

- Standardized partition identification.
- Primary and backup partition tables.
- Support for large storage devices.
- Compatibility with modern UEFI systems.
- Legacy BIOS boot support through an appropriate bootloader.

A separate MBR-based distribution may be introduced if testing demonstrates a significant compatibility benefit.

## 4. Standard partition layout

The proposed layout for a nominal 128 GB storage device is:

### Partition 1 — BIOS_BOOT

- Size: 2 MiB.
- Type: BIOS boot partition.
- Filesystem: None.
- Purpose: Legacy BIOS bootloader embedding.
- Required for the proposed GPT-based legacy BIOS implementation.

### Partition 2 — ARK_EFI

- Size: 512 MiB.
- Filesystem: FAT32.
- Type: EFI System Partition.
- Purpose: UEFI bootloader and associated boot resources.

### Partition 3 — ARK_SYSTEM

- Size: 8 GiB.
- Filesystem: ext4.
- Purpose: Linux operating environment.
- Normal operation: Read-only where practical.

The operating environment may use a compressed SquashFS root filesystem with a temporary RAM-based writable overlay.

### Partition 4 — ARK_DATA

- Size: 102 GiB for the initial Standard profile.
- Filesystem: exFAT.
- Purpose: Knowledge repository, navigation interface, AI models, source code and recovery resources.
- Normal operation: Read-only.

### Unallocated capacity

Remaining capacity shall be reserved for manufacturing differences, compatibility margins and future expansion.

Partition sizes shall be validated against actual storage devices.

The build system shall not assume that all devices advertised with the same nominal capacity provide identical usable capacity.

## 5. Partition alignment

Partitions shall use alignment boundaries of at least 1 MiB wherever practical.

The build system shall account for:

- Logical sector size.
- Physical sector size.
- Storage alignment.
- Actual device capacity.
- Bootloader requirements.

Partition identifiers and filesystem labels shall be documented.

Runtime mounting shall not depend on fixed Linux device names such as /dev/sda.

## 6. Filesystem selection

### FAT32

Used for the EFI System Partition.

Advantages:

- Broad firmware compatibility.
- Simple and established filesystem structure.

Limitations:

- Maximum individual file size below 4 GiB.
- No journaling.

### ext4

Used for the Linux operating environment.

Advantages:

- Native Linux support.
- Journaling.
- Unix permissions.
- Established recovery utilities.

Limitations:

- Limited native support outside Linux environments.

### exFAT

Used for the independently accessible knowledge repository.

Advantages:

- Broad operating system compatibility.
- Publicly documented filesystem specification.
- Support for large files.
- Support for large storage devices.

Limitations:

- No journaling.
- No native Unix permission model.
- Vulnerability to corruption during interrupted write operations.

The ARK_DATA partition shall therefore remain read-only during normal operation.

Alternative filesystems may be evaluated for future distribution profiles.

## 7. Knowledge partition directory structure

The ARK_DATA partition shall contain the following structure:

```
ARK_DATA/
|
|-- START_HERE.txt
|-- START_HERE.html
|-- START_HERE_RO.txt
|-- START_HERE_RO.html
|-- VERSION.txt
|-- LICENSES/
|
|-- knowledge/
|   |-- P0_immediate_survival/
|   |-- P1_sustainable_survival/
|   |-- P2_technological_reconstruction/
|   |-- P3_education_and_science/
|   |-- P4_culture_and_society/
|   `-- P5_extended_reference/
|
|-- library/
|   |-- encyclopedias/
|   |-- textbooks/
|   |-- technical_manuals/
|   `-- multimedia/
|
|-- ui/
|   |-- index.html
|   |-- css/
|   |-- js/
|   `-- assets/
|
|-- search/
|   |-- index.sqlite
|   `-- configuration/
|
|-- ai/
|   |-- models/
|   |-- runtime/
|   `-- configuration/
|
|-- manifests/
|   |-- archive.json
|   |-- documents.jsonl
|   |-- checksums.sha256
|   `-- signatures/
|
|-- software/
|   |-- source/
|   |-- packages/
|   |-- toolchains/
|   `-- dependencies/
|
|-- recovery/
|   |-- RECOVERY.txt
|   |-- REPLICATION.txt
|   |-- BUILD.txt
|   |-- tools/
|   `-- scripts/
|
`-- docs/
```

This structure represents the distributed archive and is distinct from the development Git repository.

## 8. Entry point documents

The root directory shall contain clearly identifiable introductory documents.

START_HERE.txt shall:

- Explain the purpose of ARK.
- Explain how to access essential knowledge.
- Identify the primary navigation interface.
- Explain how to use the archive without AI.
- Explain basic recovery and replication procedures.
- Identify the archive version.

START_HERE.html shall provide a graphical equivalent.

Romanian equivalents shall be included in the initial distribution.

Plain-text entry documents shall use UTF-8 encoding and remain readable without specialized software.

## 9. Document formats

Preferred formats:

- TXT — Plain-text instructions.
- HTML — Structured educational content.
- PDF/PDF-A — Reference documents and printable manuals.
- PNG — Diagrams and lossless illustrations.
- JPEG — Photographic material.
- SVG — Scalable technical illustrations.
- CSV — Tabular data.
- JSON — Structured configuration and metadata.
- JSONL — Sequential document metadata.
- ZIM — Extended offline libraries.
- GGUF — AI model weights.

Additional formats may be preserved when necessary, provided that their specifications or compatible offline readers are available.

Essential knowledge shall not exist exclusively in a specialized container format.

## 10. Naming conventions

Generated directory and file names shall:

- Prefer lowercase ASCII characters.
- Use underscores or hyphens as separators.
- Avoid operating-system-specific reserved characters.
- Avoid unnecessary path length.
- Avoid case-only filename distinctions.
- Remain unique within their respective directories.

Original document titles and multilingual names shall be preserved in metadata.

Root entry point documents may use uppercase names for visibility.

## 11. Document metadata format

The primary document inventory shall use UTF-8 JSON Lines.

Each line shall contain one independent JSON object.

Example:

```json
{
  "schema_version": 1,
  "id": "ARK-P0-WATER-000001",
  "title": "Example Water Safety Reference",
  "priority": "P0",
  "category": "water",
  "language": "en",
  "resource_level": ["R0", "R1"],
  "education_level": ["E0", "E1"],
  "source_class": "A",
  "source": {
    "organization": "Example Organization",
    "url": null,
    "publication_date": null
  },
  "license": null,
  "verification_status": "UNREVIEWED",
  "safety_critical": true,
  "path": "knowledge/P0_immediate_survival/water/en/example.pdf",
  "sha256": null,
  "size_bytes": null
}
```

The example is illustrative and does not represent an acquired or verified resource.

Actual distributed metadata records shall contain valid checksums, file sizes and documented redistribution permissions.

The metadata schema shall be versioned.

SQLite databases shall be generated from the primary metadata and knowledge resources.

The JSONL inventory shall remain independently readable without SQLite.

## 12. Document identification

Each managed document shall have a persistent unique identifier.

The proposed identifier format is:

ARK-[PRIORITY]-[CATEGORY]-[NUMBER]

Example:

ARK-P0-WATER-000001

Identifiers shall not change when a document is relocated.

A change in document classification shall not require reassignment of an existing identifier.

Document revisions and translations shall be linked through metadata.

Identifiers shall not be reused for unrelated resources.

## 13. Data integrity

Every managed knowledge document shall have a SHA-256 checksum.

The archive shall include a checksum manifest compatible with standard verification utilities.

Example verification command:

```
sha256sum -c manifests/checksums.sha256
```

Checksum paths shall be relative to the root of ARK_DATA.

The checksum manifest shall exclude itself and its associated signature files.

The manifest shall cover immutable distributed files.

Generated search indexes may have separate integrity records.

Checksums shall detect accidental corruption but shall not independently establish authenticity.

Optional digital signatures shall support authentication of release manifests.

Signature verification shall not be required for ordinary document access.

## 14. Runtime storage policy

Normal operation shall not modify the original knowledge repository.

Temporary files shall be stored in RAM where practical.

The following shall be treated as temporary or independently writable data:

- AI conversation history.
- Application logs.
- Temporary search data.
- Browser cache.
- User preferences.
- Downloaded or imported documents.

Persistent user storage, when supported, shall be explicitly separated from the original archive.

No persistent conversation history shall be required.

## 15. Replication

ARK shall support two replication methods.

### Image-based replication

A complete storage image shall preserve:

- Partition table.
- Bootloader.
- Operating environment.
- Knowledge repository.
- Recovery resources.

The destination device shall have sufficient actual capacity.

### File-based replication

The knowledge partition contents shall be independently copyable to compatible storage devices.

File-based copies shall preserve:

- Knowledge documents.
- Metadata.
- Directory structure.
- Integrity manifests.
- Navigation resources.
- Recovery instructions.

File-based replication shall not require the destination device to be bootable.

## 16. Long-term storage

ARK shall not assume indefinite retention from any individual storage medium.

Preservation procedures shall include:

- Multiple independent physical copies.
- Geographic separation where practical.
- Periodic integrity verification.
- Migration to replacement storage media.
- Replacement of unreliable devices.
- Preservation of essential printed documents.

The appropriate verification and migration intervals shall depend on storage technology, environmental conditions and observed reliability.

The archive shall not require an online service to verify its integrity.

## 17. Version identification

Each distribution shall include a VERSION.txt file containing:

- ARK release version.
- Build date.
- Distribution profile.
- Target architecture.
- Metadata schema version.
- Knowledge inventory revision.
- Source code revision.
- Integrity manifest identifier.

Release identification shall remain readable without executing software.

## 18. Architecture-specific components

The knowledge partition shall remain architecture-independent.

Architecture-specific components shall be identified explicitly.

Example:

```
ai/runtime/linux-x86_64/
ai/runtime/linux-aarch64/

software/packages/linux-x86_64/
software/packages/linux-aarch64/
```

ARM64 boot configurations may differ between hardware platforms.

The x86-64 partition layout shall not be assumed to provide universal ARM64 boot compatibility.

## 19. Recovery requirements

The archive shall include instructions and available utilities for:

- Reading the partition table.
- Identifying filesystems.
- Mounting knowledge storage read-only.
- Verifying file integrity.
- Recovering accessible documents.
- Rebuilding search indexes.
- Reconstructing the operating environment.
- Creating independent archive copies.

Recovery procedures shall prioritize preserving existing data before attempting repairs.

Destructive operations shall require explicit user authorization.

## 20. Fundamental principle

The storage format shall ensure that ARK remains a usable collection of human knowledge even when its original operating system, application software and AI subsystem no longer function.
zx

The storage medium is replaceable.

The software is replaceable.

The knowledge is what must be preserved.
