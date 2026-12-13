# Chemical Elements Project Progress Snapshot

**Updated:** 2026-12-13 (Asia/Tehran)  
**Repository:** `salehshahab999-gif/sentinel-command`  
**Branch:** `master`  
**Scope:** `chemical-elements-reference` only. Do not confuse this work with the main Sentinel Command application.

## Verified baseline

- The repository contains 118 element monograph drafts (Z=1–118).
- Elements 1–30 are marked "Phase I audit complete*" in `elements/INDEX.md`. This is a limited cross-check of selected baseline fields, not a full audit of the ten domains.
- Elements 31–118 are marked "Drafted (initial)".
- The ten-domain scientific standard exists in `editorial/SCIENTIFIC-STANDARDS.md`.
- PDF generation code and its GitHub Actions workflow already exist. A generated preview is not the final scientific edition.
- Comprehensive final audit remains deferred until the manuscript and final PDF are ready.

## Completed work

### Structural coverage inventory

Added and verified the structural inventory generator:

- `scripts/build_domain_gap_inventory.py`
- `.github/workflows/chemical-elements-domain-inventory.yml`
- Output: `editorial/DOMAIN-GAP-INVENTORY.csv`

The generator scans 118 files and emits 1,180 rows (118 elements × 10 domains). It records keyword evidence and document-level gap language. It is a navigation aid only: keyword matches do not establish that a domain is correct, complete, or scientifically sourced.

The initial generation step succeeded. A later Actions run generated the CSV but its commit/push step failed because the remote branch had advanced after checkout (Git rejected the non-fast-forward push). The workflow was updated with serialized runs and a rebase-before-push step. The subsequent verification run completed successfully, including the inventory commit/push step: https://github.com/salehshahab999-gif/sentinel-command/actions/runs/49044808576.

### Phase II manual gap reviews: Batches 01–05

Five consecutive groups have now been manually inspected against all ten scientific domains:

- Batch 01: elements 1–10 — `editorial/PHASE-II-BATCH-01-GAP-REVIEW.md`
- Batch 02: elements 11–20 — `editorial/PHASE-II-BATCH-02-GAP-REVIEW.md`
- Batch 03: elements 21–30 — `editorial/PHASE-II-BATCH-03-GAP-REVIEW.md`
- Batch 04: elements 31–40 — `editorial/PHASE-II-BATCH-04-GAP-REVIEW.md`
- Batch 05: elements 41–50 — `editorial/PHASE-II-BATCH-05-GAP-REVIEW.md`

The reports distinguish material absent from a draft from properties that are scientifically unknown. They do not certify completeness and do not assign an unsupported project-wide percentage.

### Current pause point: Batch 06 (elements 51–60)

The ten element files 051–060 have been fetched and read. The manual report has not yet been written, source checks are incomplete, and no edits have been made to those ten files. Exact resumption notes and initial verification flags are saved in `editorial/SESSION-CHECKPOINT-2026-12-13.md`.

### Verified corrections made in existing monographs

- Potassium (019): removed a template sentence incorrectly treating potassium as a transition metal; replaced it with alkali-metal/+1 chemistry.
- Calcium (020): corrected the same transition-metal template error; corrected the ⁴⁸Ca table status to reflect observed two-neutrino double-beta decay. ENSDF's adopted ground-state transition half-life is 5.6 × 10¹⁹ years (+1.4/−1.1 × 10¹⁹ years). The remaining five calcium isotope stability labels are explicitly marked as not yet independently re-audited.
- Cobalt (027), nickel (028), copper (029): removed copied group-12 zinc text and replaced it with element-specific chemistry.
- Gallium (031), germanium (032): removed an irrelevant arsenic/selenium caution copied into their files and added element-specific distinctions.
- Yttrium (039): removed an unrelated zirconium atomic-weight note.
- Niobium (041), molybdenum (042): removed the same copied zirconium note.
- Technetium (043): repaired a malformed RSC link.
- Ruthenium (044): corrected a truncated RSC URL and removed copied technetium-specific nuclear/radiochemical text.
- Rhodium (045), palladium (046): removed copied technetium-specific nuclear/spectral statements and irrelevant IAEA Tc-99m references; replaced with element-specific evaluation notes.
- Cadmium (048): replaced the misleading phrase "multiple stable isotopes" with an accurate distinction between natural abundance and nuclear stability. Added the measured ¹¹³Cd β⁻ half-life, (8.04 ± 0.05) × 10¹⁵ years, and the NNDC-recorded observed double-beta transition for ¹¹⁶Cd.

## Current next-work sequence

1. Resume the already-started inspection of elements 51–60: the ten files have been read, but the Batch 06 report and any source-supported corrections are still pending. See `editorial/SESSION-CHECKPOINT-2026-12-13.md`.
2. Expand the authoritative/primary source map for batches, prioritizing ENSDF/NuDat, current NIST ASD, property-specific physical/thermodynamic sources, and national occupational-health authorities.
3. Start claim-level content expansion in existing monographs, beginning with high-confidence, source-traceable fields. Do not add uncited numerical tables merely to make chapters longer.
4. Normalize data labels (MEASURED, EVALUATED, CALCULATED, ESTIMATED, UNKNOWN), uncertainty, conditions, DOI/stable URL, version and access date.
5. Integrate and normalize all 118 entries without rewriting completed material from scratch.
6. Build and inspect the final PDF.
7. Only then perform the comprehensive final audit and release review.

## Required ten domains

1. Identity, classification, discovery, etymology.
2. Atomic structure, electron configuration, term symbols, quantum properties.
3. Ionization energies, electron affinity, atomic spectroscopy.
4. Nuclear structure, isotopes, decay modes, half-lives, evaluated nuclear data.
5. Physical properties with measurement conditions and phase.
6. Thermodynamic properties and chemical reactivity.
7. Bonding, compounds, oxidation states, coordination chemistry.
8. Materials properties, crystal structures, applications.
9. Toxicology, radiological hazards, handling precautions.
10. References, data provenance, uncertainty, limitations.

## Working rules

- Do not call all ten domains complete for any element without inspecting its actual content and sources.
- Do not invent a project-wide completion percentage.
- Do not rerun or restart completed work unnecessarily.
- Do not begin the comprehensive final audit before content integration and final PDF production.
- Distinguish structural scanning from scientific review.
- Preserve the existing monographs and expand them in place; do not rebuild completed content from scratch.
