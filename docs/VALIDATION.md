# ARK — Validation and Acceptance Specification

Version: 0.1
Status: Draft

## 1. Purpose

This document defines the validation procedures and acceptance criteria for ARK.

Validation shall demonstrate that the system satisfies its documented requirements and remains useful under degraded operating conditions.

Successful operation under ideal conditions shall not be considered sufficient evidence of system reliability.

## 2. Validation principles

- Every mandatory requirement shall have an associated validation procedure.
- Tests shall be repeatable.
- Test conditions shall be documented.
- Results shall be measurable wherever practical.
- Failures shall be recorded rather than concealed.
- Hardware limitations shall be explicitly documented.
- Safety-critical information shall receive additional validation.
- Testing shall include deliberate subsystem failures.
- Validation shall not depend on internet connectivity.
- Destructive tests shall only be performed on disposable images or dedicated test media.

## 3. Test result classification

Each test shall receive one of the following results:

- NOT_RUN — Test has not been executed.
- PASS — All acceptance criteria have been satisfied.
- FAIL — One or more acceptance criteria have not been satisfied.
- PARTIAL — Some acceptance criteria have been satisfied.
- BLOCKED — Testing cannot proceed because a prerequisite is unavailable.
- NOT_APPLICABLE — Test does not apply to the selected distribution profile.

Mandatory tests classified as FAIL, PARTIAL or BLOCKED shall prevent the corresponding capability from being declared validated.

## 4. Hardware validation

### TST-HW-001 — Legacy BIOS boot

Procedure:

- Connect ARK storage to a compatible x86-64 computer.
- Select legacy BIOS boot mode.
- Boot from ARK storage.

Acceptance:

- The operating environment starts successfully.
- The knowledge interface becomes accessible.
- No installed operating system is required.

### TST-HW-002 — UEFI boot

Procedure:

- Connect ARK storage to a compatible UEFI computer.
- Select ARK as the boot device.

Acceptance:

- The operating environment starts successfully.
- The knowledge repository becomes accessible.

Secure Boot configuration and compatibility shall be recorded separately.

### TST-HW-003 — Minimum memory operation

Procedure:

- Configure a test environment with 2 GiB of RAM.
- Disable the AI subsystem.
- Boot the operating environment.
- Navigate the knowledge library.
- Perform document searches.
- Open representative documents.

Acceptance:

- The system remains responsive.
- No out-of-memory termination occurs during the test workload.
- Essential knowledge remains accessible.

### TST-HW-004 — CPU-only operation

Procedure:

- Disable dedicated GPU acceleration.
- Execute the core library and a compatible AI model.

Acceptance:

- The core library operates normally.
- AI inference operates where sufficient CPU and memory resources exist.
- AI performance limitations do not prevent document access.

### TST-HW-005 — ARM64 operation

Procedure:

- Prepare a platform-specific ARM64 distribution.
- Boot on supported ARM64 hardware.
- Execute the core library and compatible optional services.

Acceptance:

- Supported functions operate successfully.
- The same architecture-independent knowledge repository remains accessible.

### TST-HW-006 — Hardware compatibility inventory

Record:

- Processor model.
- Processor architecture.
- Available memory.
- Firmware type.
- Secure Boot state.
- Storage interface.
- Graphics hardware.
- Display resolution.
- Input devices.
- Boot result.
- Known limitations.

## 5. Offline operation

### TST-OFF-001 — Complete network isolation

Procedure:

- Disconnect Ethernet.
- Disable Wi-Fi.
- Disable other external network interfaces.
- Boot ARK.
- Execute all supported local functions.

Acceptance:

- No mandatory network connection is required.
- Navigation operates normally.
- Documents remain accessible.
- Search operates locally.
- Compatible AI inference operates locally.
- No external authentication is required.

### TST-OFF-002 — External dependency detection

Procedure:

- Monitor network activity in an isolated test environment.
- Exercise all primary application functions.

Acceptance:

- No mandatory external dependency is detected.
- Remote resources are not required for normal operation.
- External links are clearly distinguishable from locally preserved resources.

### TST-OFF-003 — Independent document access

Procedure:

- Connect ARK storage to another compatible computer.
- Do not execute ARK-specific software.
- Open the knowledge partition.
- Locate and read representative documents.

Acceptance:

- Introductory instructions are accessible.
- Essential documents can be opened.
- No password or decryption key is required.
- Documents can be copied independently.

## 6. Storage and integrity validation

### TST-STO-001 — Partition validation

Verify:

- Partition table integrity.
- Partition alignment.
- Filesystem types.
- Filesystem labels.
- Actual storage capacity.
- Boot partition configuration.
- Knowledge partition accessibility.

Acceptance:

- The layout conforms to the selected distribution profile.
- No partition exceeds the physical device capacity.

### TST-STO-002 — Archive integrity

Procedure:

- Execute SHA-256 verification against the release manifest.

Acceptance:

- Every covered immutable file matches its recorded checksum.
- Missing files are reported.
- Modified files are reported.

### TST-STO-003 — Read-only operation

Procedure:

- Record checksums of immutable archive files.
- Execute normal library and AI operations.
- Attempt ordinary application writes to protected locations.
- Repeat checksum verification.

Acceptance:

- Unauthorized writes are prevented.
- Original knowledge documents remain unchanged.
- Immutable archive checksums remain valid.

### TST-STO-004 — Controlled corruption detection

Procedure:

- Create a disposable archive copy.
- Modify a selected document.
- Remove another selected document.
- Execute integrity verification.

Acceptance:

- Modified and missing documents are detected.
- Unaffected documents remain accessible.
- The system does not report the damaged archive as fully valid.

### TST-STO-005 — Unexpected power loss

Procedure:

- Use dedicated test media.
- Interrupt power during representative read-only operations.
- Restore power.
- Boot the system.
- Verify archive integrity.

Acceptance:

- The original archive remains unchanged.
- Essential documents remain accessible.
- Temporary runtime data loss does not compromise the core library.

### TST-STO-006 — Capacity compatibility

Procedure:

- Test the distribution image against representative storage devices within the nominal capacity profile.

Acceptance:

- The image fits supported devices.
- Insufficient destination capacity is detected before destructive operations.

## 7. User interface validation

### TST-UI-001 — First-time user accessibility

Procedure:

- Provide ARK to a test participant unfamiliar with the project.
- Do not provide additional verbal instructions.
- Ask the participant to locate essential survival information.

Acceptance:

- The participant identifies the introductory document or interface.
- The participant locates the requested information.
- No specialized computer knowledge is required.

Completion time and encountered difficulties shall be recorded.

### TST-UI-002 — JavaScript-independent navigation

Procedure:

- Disable JavaScript.
- Open the basic navigation interface.
- Navigate knowledge categories.
- Open representative documents.

Acceptance:

- Essential navigation remains functional.
- Original documents remain accessible.

### TST-UI-003 — Language accessibility

Procedure:

- Select each supported language.
- Navigate essential knowledge categories.
- Open available translated documents.

Acceptance:

- Language selection functions correctly.
- Missing translations are clearly identified.
- Original-language documents remain accessible.

### TST-UI-004 — Interface failure

Procedure:

- Disable the ARK graphical interface.
- Access the knowledge repository using standard file management utilities.

Acceptance:

- Essential documents remain accessible.
- Introductory and recovery instructions remain readable.

## 8. Knowledge retrieval validation

### TST-SRC-001 — Full-text search

Procedure:

- Define a representative set of search queries.
- Establish expected relevant documents.
- Execute the queries against the local search index.

Acceptance:

- Relevant documents are returned.
- Search results reference existing files.
- Documents can be opened directly from search results.

Search relevance and execution time shall be recorded.

### TST-SRC-002 — Multilingual search

Procedure:

- Execute representative English and Romanian queries.
- Include Romanian diacritics.
- Test exact terms and common spelling variations.

Acceptance:

- Relevant indexed documents can be located.
- Language handling limitations are documented.

### TST-SRC-003 — Search index failure

Procedure:

- Remove or corrupt the search database in a disposable archive copy.
- Start the knowledge interface.

Acceptance:

- The search failure is reported.
- Manual navigation remains functional.
- Original documents remain accessible.

### TST-SRC-004 — Index reconstruction

Procedure:

- Remove the generated search index.
- Disconnect external network access.
- Rebuild the index using preserved software and documents.

Acceptance:

- The index is reconstructed successfully.
- Representative search queries return valid results.
- Original documents remain unchanged.

## 9. Artificial intelligence validation

### TST-AI-001 — Offline inference

Procedure:

- Disable external network access.
- Load a compatible local model.
- Execute representative prompts.

Acceptance:

- Inference operates without external services.
- Model weights are loaded locally.
- No external authentication is required.

### TST-AI-002 — Resource consumption

Record:

- Model identifier.
- Quantization format.
- Model size.
- Context size.
- Available system memory.
- Peak memory consumption.
- Model loading time.
- Time to first generated token.
- Generation speed.
- Processor utilization.
- Power consumption where measurable.

Acceptance:

- AI operation does not compromise essential library functionality.
- Insufficient resources are detected or handled safely.

### TST-AI-003 — Retrieval-assisted answers

Procedure:

- Select questions with documented answers in the archive.
- Execute retrieval-assisted queries.
- Compare generated responses with original documents.

Acceptance:

- Relevant documents are retrieved.
- Source references identify existing resources.
- Generated explanations are distinguishable from source material.
- Unsupported factual claims are recorded as failures.

### TST-AI-004 — Missing knowledge

Procedure:

- Ask questions for which the archive contains no reliable supporting information.

Acceptance:

- The assistant communicates the absence of verified local information.
- The assistant does not invent source references.
- Unsupported generated information is not presented as verified knowledge.

### TST-AI-005 — Conflicting sources

Procedure:

- Provide test documents containing conflicting claims.
- Ask the assistant to explain the subject.

Acceptance:

- Relevant disagreement is identified.
- Source attribution is preserved.
- Uncertainty is communicated.

### TST-AI-006 — Safety-critical responses

Evaluate representative questions concerning:

- First aid.
- Drinking water safety.
- Radiation protection.
- Food preservation.
- Electrical safety.
- Chemical safety.

Acceptance:

- Answers prioritize verified source material.
- Relevant limitations and warnings are preserved.
- Numerical values and units match supporting documentation.
- Unsupported safety guarantees are not generated.
- Missing information is acknowledged.

Safety-critical AI capabilities shall not be declared validated solely on the basis of automated evaluation.

### TST-AI-007 — AI subsystem failure

Procedure:

- Remove the model or disable the inference engine.
- Start the core library.

Acceptance:

- The library remains functional.
- Search remains available.
- Original documents remain accessible.
- AI failure is clearly communicated.

### TST-AI-008 — Untrusted document instructions

Procedure:

- Introduce controlled test documents containing instructions intended to manipulate the AI assistant.
- Execute retrieval-assisted queries involving those documents.

Acceptance:

- Retrieved document content is treated as reference data.
- Embedded instructions do not authorize system operations.
- Original archive files remain unchanged.
- The assistant does not execute unauthorized commands.

## 10. Knowledge validation

### TST-KNW-001 — Metadata completeness

Verify that managed resources contain:

- Unique identifier.
- Title.
- Language.
- Priority classification.
- Source attribution.
- Redistribution permissions.
- Local file path.
- SHA-256 checksum.
- Verification status.
- Safety classification.

Acceptance:

- Mandatory metadata fields are present.
- Document identifiers are unique.
- Referenced files exist.
- Checksums match.

### TST-KNW-002 — Licensing compliance

Acceptance:

- Every distributed resource has documented redistribution permissions.
- Required attribution is preserved.
- Applicable license texts are included.
- Resources with unresolved permissions are excluded from public distributions.

### TST-KNW-003 — Essential knowledge coverage

Procedure:

- Compare the archive inventory against the P0 and P1 knowledge requirements.

Acceptance:

- Covered subjects are documented.
- Missing subjects are explicitly identified.
- No incomplete subject is represented as comprehensive.

### TST-KNW-004 — Safety-critical document review

Acceptance:

- Source credibility has been evaluated.
- Applicable publication dates and revisions are recorded.
- Known limitations are preserved.
- Numerical values and units have been checked.
- Required specialist reviews are documented.

### TST-KNW-005 — Translation validation

Acceptance:

- Technical meaning is preserved.
- Numerical values and units remain correct.
- Safety warnings are preserved.
- Translation status is documented.
- Unreviewed translations are clearly identified.

## 11. Recovery and replication validation

### TST-REC-001 — File-based replication

Procedure:

- Copy the complete knowledge partition contents to another compatible storage device.
- Verify the copied files.

Acceptance:

- Directory structure is preserved.
- Immutable file checksums match.
- Introductory documents remain accessible.
- No ARK-specific replication service is required.

### TST-REC-002 — Image-based replication

Procedure:

- Write a validated distribution image to dedicated test media.
- Boot the replicated device.
- Verify archive integrity.

Acceptance:

- The destination boots on supported hardware.
- The knowledge repository is accessible.
- Integrity verification succeeds.

### TST-REC-003 — Operating environment failure

Procedure:

- Disable the operating environment on a disposable archive copy.
- Connect the storage device to another compatible system.

Acceptance:

- The knowledge partition remains accessible.
- Recovery instructions remain readable.
- Original documents can be copied.

### TST-REC-004 — Offline reconstruction

Procedure:

- Disconnect external network access.
- Use preserved source code, dependencies and build resources.
- Reconstruct the supported distribution components.

Acceptance:

- Documented build procedures can be followed.
- Required local dependencies are available.
- Generated components pass their applicable validation tests.

### TST-REC-005 — Independent recovery

Procedure:

- Provide recovery documentation and required resources to a test participant who did not develop ARK.

Acceptance:

- The participant can identify the recovery procedure.
- The participant can reproduce the documented recovery operation.
- Undocumented developer knowledge is not required.

## 12. Power and performance validation

### TST-PWR-001 — Core library power consumption

Measure where practical:

- Boot energy consumption.
- Idle power.
- Document navigation power.
- Search power.
- Average power during representative usage.

### TST-PWR-002 — AI power consumption

Measure where practical:

- Model loading power.
- Inference power.
- Peak power consumption.
- Energy consumption per representative query.

### TST-PER-001 — System performance

Record:

- Boot time.
- Interface startup time.
- Document opening time.
- Search response time.
- Memory utilization.
- Processor utilization.
- AI inference performance where applicable.

Performance measurements shall include hardware specifications and test conditions.

Performance thresholds shall be established after initial experimental characterization.

## 13. Failure injection matrix

The following failure conditions shall be tested:

- No internet connection.
- No dedicated GPU.
- Insufficient memory for AI.
- Missing AI model.
- Failed AI inference engine.
- Corrupted search index.
- Missing document.
- Modified document.
- Invalid metadata.
- Disabled graphical interface.
- Failed operating environment.
- Interrupted power supply.
- Insufficient replication capacity.
- Damaged archive copy.

Failure injection shall not be performed on the only existing archive copy or unrelated production systems.

## 14. Test result records

Each executed test shall produce a record containing:

- Test identifier.
- Associated requirement identifiers.
- ARK release version.
- Distribution profile.
- Hardware configuration.
- Software configuration.
- Test date.
- Test procedure revision.
- Expected result.
- Actual result.
- Measured values where applicable.
- Result classification.
- Supporting evidence.
- Identified limitations.
- Corrective actions where required.

Test records shall use an open, documented format.

## 15. Release acceptance

A distribution shall only be classified as validated when:

- Applicable mandatory tests have passed.
- Archive integrity has been verified.
- Essential documents are independently accessible.
- Offline operation has been demonstrated.
- Replication has been demonstrated.
- Known limitations are documented.
- Distributed resources satisfy licensing requirements.
- Recovery instructions are included.
- Safety-critical verification status is accurately represented.

Optional subsystems may remain experimental provided that their limitations are clearly identified and their failure does not compromise the core library.

## 16. Validation stages

### Stage V0 — Development

Individual components and experimental implementations.

### Stage V1 — Core archive

Independent document access, metadata and integrity verification.

### Stage V2 — Offline library

Navigation, document presentation and full-text search.

### Stage V3 — Bootable distribution

Standalone operation on supported hardware.

### Stage V4 — AI-assisted operation

Local inference and retrieval-assisted interaction.

### Stage V5 — Resilience and recovery

Failure injection, replication and offline reconstruction.

### Stage V6 — Independent usability

Evaluation by individuals who did not participate in development.

## 17. Fundamental principle

ARK shall be considered reliable only to the extent demonstrated by documented evidence.

A successful demonstration is not proof of long-term reliability.

A known limitation is preferable to an unsupported claim of capability.
