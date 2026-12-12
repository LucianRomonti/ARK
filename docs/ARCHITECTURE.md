# ARK — System Architecture

Version: 0.1
Status: Draft

## 1. Architectural objectives

ARK shall implement a modular, layered architecture designed for long-term knowledge preservation, accessibility, resource efficiency and graceful degradation.

The system shall prioritize the preservation and accessibility of information over computational performance or interface complexity.

No optional subsystem shall become a mandatory dependency of the core knowledge repository.

## 2. Architectural layers

### Layer 0 — Physical storage

Responsibilities:

- Persistent storage of the operating environment, knowledge and software.
- Unencrypted access to archived information.
- Independent replication and integrity verification.
- Compatibility with commonly available storage interfaces.

Supported storage technologies may include:

- USB flash storage.
- SATA and NVMe solid-state drives.
- Mechanical hard drives.
- Archival optical media.
- Future compatible non-volatile storage technologies.

No individual storage technology shall be considered permanently reliable.

### Layer 1 — Knowledge repository

The knowledge repository constitutes the fundamental component of ARK.

Responsibilities:

- Storage of original reference documents.
- Storage of curated educational and survival material.
- Organization of information by subject and priority.
- Preservation of source attribution, publication dates and licenses.
- Preservation of illustrations, diagrams and reference tables.

Preferred formats:

- UTF-8 plain text.
- HTML.
- PDF and PDF/A.
- PNG and JPEG.
- SVG.
- CSV.
- JSON.
- ZIM for extended offline libraries.

Essential knowledge shall remain accessible without the ARK application, search engine or AI subsystem.

### Layer 2 — Operating environment

The primary operating environment shall be based on Debian Linux.

Responsibilities:

- Bootable standalone operation.
- Hardware initialization.
- Filesystem access.
- Display and input device support.
- Local application execution.
- Memory and resource management.

The initial target architecture shall be x86-64, supporting legacy BIOS and UEFI where hardware permits.

ARM64 shall be implemented as a secondary architecture using a platform-specific boot environment.

The operating environment shall minimize persistent writes and support read-only operation wherever practical.

### Layer 3 — User interface

The primary interface shall use locally stored HTML and CSS.

Responsibilities:

- Presentation of introductory instructions.
- Navigation between knowledge domains.
- Access to essential survival information.
- Document presentation.
- Language selection.
- Access to optional search and AI services.

The interface shall not require:

- Internet connectivity.
- External authentication.
- Remote fonts or libraries.
- External JavaScript services.
- Proprietary browser extensions.

The basic navigation interface shall remain functional without JavaScript.

### Layer 4 — Knowledge retrieval

The retrieval subsystem shall provide efficient access to archived information.

Initial implementation:

- SQLite database.
- FTS5 full-text search.
- Document metadata indexing.
- Language-aware search where practical.

Optional extensions:

- Semantic embeddings.
- Vector similarity search.
- Hybrid retrieval.
- Document summarization.

Search indexes shall be considered reproducible artifacts.

The original documents shall remain accessible if the indexes become corrupted or unavailable.

### Layer 5 — Artificial intelligence

The AI subsystem shall provide an optional natural-language interface to the knowledge repository.

Initial inference engine:

- llama.cpp.
- GGUF model format.
- CPU-first execution.
- Optional hardware acceleration.

Responsibilities:

- Natural-language knowledge retrieval.
- Explanation of technical concepts.
- Translation.
- Educational assistance.
- Mathematical and engineering assistance.
- Contextual interpretation of archived documentation.

The AI subsystem shall not modify original knowledge documents.

Safety-critical responses shall reference verified source material and distinguish retrieved information from generated explanations.

The AI subsystem shall communicate uncertainty and shall not present unsupported generated information as verified fact.

## 3. Functional operating modes

### MODE-001 — Direct archive access

Requirements:

- Compatible storage reader.
- Existing operating system or document-reading environment.

Capabilities:

- Access to introductory instructions.
- Manual document navigation.
- Reading and copying archived knowledge.

No ARK-specific software shall be required.

### MODE-002 — Standalone library

Requirements:

- Compatible bootable computer.
- Sufficient memory for the operating environment.

Capabilities:

- Standalone Linux operation.
- Graphical knowledge navigation.
- Document reading.
- Offline full-text search.

No AI model shall be required.

### MODE-003 — AI-assisted library

Requirements:

- Standalone library or compatible Linux environment.
- Sufficient memory and processing resources.

Capabilities:

- All standalone library functions.
- Natural-language interaction.
- Retrieval-assisted explanations.
- Educational assistance and translation.

### MODE-004 — Recovery and replication

Capabilities:

- Archive integrity verification.
- Creation of additional copies.
- Reconstruction of search indexes.
- Recovery of damaged software components.
- Reconstruction of the operating environment using preserved resources.

## 4. Data architecture

The following data categories shall remain logically separated:

- Operating system.
- Original knowledge documents.
- Curated knowledge documents.
- Document metadata.
- Generated search indexes.
- AI models.
- Application software.
- Build and recovery resources.
- Temporary runtime data.

Original documents shall not be modified by indexing, AI inference or normal user interaction.

Temporary runtime data should be stored in RAM where practical.

Optional persistent user data shall remain separate from the original archive.

## 5. Document metadata

Each managed knowledge resource shall have an associated metadata record.

The proposed metadata fields are:

- Unique identifier.
- Title.
- Subject category.
- Priority.
- Language.
- Author or issuing organization.
- Original source.
- Publication date.
- Revision or edition.
- Acquisition date.
- License.
- Local file path.
- SHA-256 checksum.
- Verification status.
- Safety classification.

Metadata shall use an open, documented format.

## 6. Resource management

The system shall detect or establish available hardware resources, including:

- Processor architecture.
- Supported processor instruction sets.
- Available memory.
- Available storage.
- Optional hardware acceleration.

Optional services shall only be enabled when sufficient resources are available.

The AI subsystem shall not start automatically if doing so would compromise basic library operation.

## 7. Security and integrity

ARK shall not encrypt essential knowledge.

The system shall implement:

- SHA-256 integrity verification.
- Read-only operation where practical.
- Separation of executable software and archived documents.
- Protection against accidental modification.
- Explicit authorization for destructive storage operations.

Checksums shall be used to detect corruption.

Trusted or independently authenticated manifests shall be required when verification of authenticity is necessary.

The system shall not automatically execute software contained within archived knowledge documents.

## 8. Failure handling

The system shall support graceful degradation.

- AI failure: continue with document search and navigation.
- Search failure: continue with manual navigation.
- Interface failure: continue with direct document access.
- Operating system failure: access knowledge using another compatible system.
- Storage corruption: recover affected resources from independent copies.
- Complete electronic failure: rely on separately preserved printed essential knowledge.

## 9. Build architecture

The build system shall implement the following logical stages:

1. Acquire resources.
2. Verify downloaded resources.
3. Validate metadata and licenses.
4. Organize knowledge.
5. Generate search indexes.
6. Assemble the operating environment.
7. Integrate optional AI components.
8. Generate distribution images.
9. Validate offline operation.
10. Generate integrity manifests.
11. Replicate the archive.

Build procedures shall be documented and reproducible.

Offline reconstruction shall be supported when all required resources have been preserved locally.

## 10. Repository organization

- docs/ — System documentation.
- boot/ — Boot configuration.
- linux/ — Operating environment configuration.
- src/ — Application source code.
- ui/ — User interface.
- ai/ — AI subsystem.
- knowledge/ — Curated knowledge.
- manifests/ — Resource metadata and integrity records.
- scripts/ — Build and maintenance scripts.
- tests/ — Validation procedures.
- recovery/ — Recovery and replication instructions.
- downloads/ — Acquired external resources.
- build/ — Generated build artifacts.

Downloaded resources and generated artifacts shall not be stored in the primary Git repository.

## 11. Architectural constraints

- No mandatory internet connectivity.
- No mandatory GPU.
- No mandatory external services.
- No mandatory proprietary operating system.
- No mandatory AI subsystem.
- No mandatory database server.
- No mandatory container runtime.
- No encryption of essential knowledge.
- No single point of failure across independent archive copies.

## 12. Initial implementation targets

- Distribution capacity: 128 GB nominal.
- Primary architecture: x86-64.
- Secondary architecture: ARM64.
- Operating environment: Debian Linux.
- Core library memory target: 2 GB.
- Interface: HTML and CSS.
- Search: SQLite FTS5.
- AI inference: llama.cpp.
- Initial languages: English and Romania
These targets are provisional and shall be validated experimentally.

## 13. Fundamental architectural principle

Every additional layer of technology shall improve access to knowledge without becoming a prerequisite for its preservation.

The knowledge must survive the failure of the software designed to present it.
