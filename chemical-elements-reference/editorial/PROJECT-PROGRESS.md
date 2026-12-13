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

## Current task completed

A structural inventory generator and GitHub Actions workflow have been added:

- `scripts/build_domain_gap_inventory.py`
- `.github/workflows/chemical-elements-domain-inventory.yml`
- Output: `editorial/DOMAIN-GAP-INVENTORY.csv`

The first successful run scanned 118 files and generated 1,180 rows (118 elements × 10 domains). The inventory records keyword evidence and document-level gap language. It is a navigation aid only: keyword matches do not establish that a domain is correct, complete, or scientifically sourced.

Workflow run: https://github.com/salehshahab999-gif/sentinel-command/actions/runs/49044325196

## Next work sequence

1. Inspect the generated inventory and element drafts to identify real missing or shallow content, not just missing keywords.
2. Build a human-readable per-element gap list against all ten required domains.
3. Continue expanding existing drafts; do not rewrite from scratch or duplicate material.
4. For every new or corrected scientific claim, use the appropriate authoritative source and preserve evidence labels (MEASURED, EVALUATED, CALCULATED, ESTIMATED, UNKNOWN), uncertainty, conditions, DOI/stable URL, version, and access date.
5. Prioritize specialist source coverage: CIAAW for atomic weights/isotopic composition; NIST ASD for atomic spectra and ionization; ENSDF/NuDat for nuclear structure and decay; property-specific primary literature/evaluated handbooks for physical, thermodynamic, and materials data; authoritative toxicology/safety agencies for hazards.
6. Integrate and normalize all 118 entries.
7. Build and inspect the final PDF.
8. Only then perform the comprehensive final audit and release review.

## Required ten domains

1. Identity, classification, discovery, etymology.
2. Atomic structure, electron configuration, term symbols, quantum properties.
3. Ionization energies, electron affinity, atomic spectroscopy.
4. Nuclear structure, isotopes, decay modes, half-lives, evaluated nuclear data.
5. Physical properties with conditions and phase.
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
