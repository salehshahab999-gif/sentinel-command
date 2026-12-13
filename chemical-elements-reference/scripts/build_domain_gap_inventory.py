#!/usr/bin/env python3
"""Create a structural coverage inventory for the 118 element drafts.

This is a navigation/progress aid only. Keyword presence is NOT scientific
validation, completeness, or the final audit.
"""
from pathlib import Path
import csv
import re

ROOT = Path(__file__).resolve().parents[1]
ELEMENTS = ROOT / "elements"
OUT = ROOT / "editorial" / "DOMAIN-GAP-INVENTORY.csv"

DOMAINS = [
    ("01_identity_discovery_etymology", r"discovery|discovered|etymolog|nomenclature|name derives|named after|classification"),
    ("02_atomic_quantum_structure", r"electron configuration|ground.state|term symbol|atomic structure|quantum"),
    ("03_ionization_spectroscopy", r"ionization|spectroscop|electron affinity|transition probabilit|energy level"),
    ("04_nuclear_isotopes_decay", r"isotope|half.life|decay|nuclear|nuclide"),
    ("05_physical_properties", r"melting point|boiling point|density|crystal|physical propert|phase at|conductivity"),
    ("06_thermodynamics_reactivity", r"thermodynamic|enthalpy|entropy|heat capacity|reactivity|reaction"),
    ("07_bonding_compounds_oxidation", r"oxidation state|compound|bonding|coordination|chemical behavio"),
    ("08_materials_crystal_applications", r"application|materials science|semiconductor|alloy|industrial use|crystal structure"),
    ("09_toxicology_radiological_safety", r"toxic|hazard|safety|handling|exposure|radiological"),
    ("10_references_provenance_uncertainty", r"references|data quality|evidence status|uncertainty|source|doi"),
]
GAP_WORDS = re.compile(
    r"pending|not yet|remain(?:s|ing)?|requires? .*?(?:review|extraction|evaluation|verification|compilation)|"
    r"must be .*?(?:checked|compiled|verified)|incomplete|unknown",
    re.IGNORECASE,
)

def main():
    files = sorted(ELEMENTS.glob("[0-9][0-9][0-9]-*.md"))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["element_file", "domain", "keyword_evidence", "document_level_gap_language", "matched_terms", "note"])
        for path in files:
            text = path.read_text(encoding="utf-8")
            gap_hits = sorted(set(m.group(0) for m in GAP_WORDS.finditer(text)))
            for domain, pattern in DOMAINS:
                hits = sorted(set(re.findall(pattern, text, flags=re.IGNORECASE)))
                writer.writerow([
                    path.name,
                    domain,
                    "TEXT_FOUND" if hits else "NOT_DETECTED",
                    "GAP_LANGUAGE_PRESENT" if gap_hits else "NO_GAP_PHRASE_DETECTED",
                    "; ".join(hits),
                    "Structural keyword scan only; no scientific correctness/completeness claim. Manual review required."
                ])
    print(f"Scanned {len(files)} element drafts; wrote {OUT.relative_to(ROOT)}")
    print("WARNING: keyword matches do not establish correctness or completeness.")

if __name__ == "__main__":
    main()
