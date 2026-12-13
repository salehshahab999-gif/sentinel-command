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

### Phase II manual gap review: Batch 01

Manually inspected the existing monographs for elements 1–10 against all ten scientific domains and recorded element-specific findings in:

- `editorial/PHASE-II-BATCH-01-GAP-REVIEW.md`

Key findings:
- The limited Phase I baseline is present for elements 1–10: CIAAW 2024 standard atomic weights / representative stable-isotope compositions and NIST ASD 5.12 first ionization energies / ground-state terms.
- The drafts remain concise overviews, not complete advanced monographs.
- Major shared gaps include nuclide-by-nuclide evaluated nuclear data, electron affinities and broader spectroscopy, physical/thermodynamic properties with conditions, systematic bonding and compound chemistry, materials/crystal data, specialist safety information, and claim-level references.
- The review distinguishes "not documented in the draft" from scientifically "unknown". No completeness claim or project-wide percentage is inferred.


### Phase II manual gap review: Batch 02

Manually inspected the existing monographs for elements 11–20 and recorded domain-level and element-specific findings in:

- `editorial/PHASE-II-BATCH-02-GAP-REVIEW.md`

Two content corrections and one nuclear-data correction were committed in the existing monographs:

- Potassium (019): removed a template sentence incorrectly describing its chemistry as transition-metal/ligand-field chemistry; replaced it with alkali-metal/+1 chemistry.
- Calcium (020): removed the same incorrect transition-metal template sentence; replaced it with alkaline-earth/+2 chemistry.
- Calcium-48: corrected its isotope-table status. ENSDF documents observed two-neutrino double-beta decay to the ground state of titanium-48, with an adopted half-life of 5.6 × 10¹⁹ years (+1.4/−1.1 × 10¹⁹ years). CIAAW isotope fractions are not themselves a nuclear-stability evaluation.

The remaining nine elements in this batch were inspected for content and domain gaps; no unverified numerical additions were made.


### Phase II manual gap review: Batch 03

Manually inspected the existing monographs for elements 21–30 and recorded element-specific findings in:

- `editorial/PHASE-II-BATCH-03-GAP-REVIEW.md`

Three copied zinc/group-12 template statements were found in the atomic-context paragraphs for cobalt (027), nickel (028) and copper (029). They were replaced with element-specific oxidation-state/coordination summaries and the existing RSC element-page citation was attached.

The review also identified missing inline citation markers on some Fe–Zn standard atomic-weight headers, reliance on secondary RSC physical fact-box values in some expanded entries, and the need to keep ion-stage-specific spectroscopy sources tightly mapped to the claims they support.


### Phase II manual gap review: Batch 04

Manually inspected the existing monographs for elements 31–40 and recorded the element-specific findings in:

- `editorial/PHASE-II-BATCH-04-GAP-REVIEW.md`

Three cross-element template remnants were corrected in the monographs:

- Gallium (031): removed a caution copied from arsenic/selenium and replaced it with a gallium-specific materials/form distinction.
- Germanium (032): removed the same unrelated arsenic/selenium caution and replaced it with a germanium form/speciation distinction.
- Yttrium (039): removed an unrelated zirconium atomic-weight note copied into the yttrium file. The relevant zirconium note remains in element 040.

The review also records the need to verify long-lived double-beta emitters (⁸²Se, ⁷⁸Kr, ⁸⁶Kr and ⁹⁶Zr) against direct current evaluated nuclear data, rather than relying on approximate prose.

## Current next-work sequence

1. Continue manual gap review with elements 41–50, using the same ten-domain rubric.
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
