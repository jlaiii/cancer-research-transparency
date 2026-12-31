# Agent assignments — cancer-research-transparency

Orchestrator: Dossier (parent, `/root/research/cancer-research-transparency/`).
Shared brief: `team-work/00_SHARED_BRIEF.md` (read by every lane before its first tool call).
Lane directory: `team-work/<lane>/` — each lane owns its own directory and writes there only.

## Wave 1 — evidence gathering (dispatched 2026-12-31, delegation deleg_40994303)

| Lane | Team | Scope | Deliverable directory |
|------|------|-------|-----------------------|
| A1-pharma-economics | A | Oncology revenue, R&D, patents/exclusivity, pricing, acquisitions, documented commercial influence on research | `team-work/A1-pharma-economics/` |
| A2-conflicts | A | Sponsorship bias evidence, Open Payments, disclosure quality, documented COI cases | `team-work/A2-conflicts/` |
| B1-trial-reporting | B | Completed trials with/without posted results (original count from CT.gov v2), timeliness, enforcement | `team-work/B1-trial-reporting/` |
| B2-outcome-switching | B | Registry-vs-publication outcome discrepancies, endpoint switching, surrogate endpoints, bevacizumab 2011 | `team-work/B2-outcome-switching/` |
| C1-effectiveness | C | Landmark modality results with absolute benefit, endpoint distinctions, beneficiary share, long-term survival | `team-work/C1-effectiveness/` |
| C2-cost | C | Cost of development (contested), launch prices, cost-effectiveness, approvals without OS gain, repurposed drugs | `team-work/C2-cost/` |
| C3-emerging | C | Attrition rates, reproducibility, translation gap, precision reach, emerging modalities 2025 | `team-work/C3-emerging/` |
| D1-fraud | D | Documented image duplication / fabrication cases + quantitative context, mass retractions, paper mills | `team-work/D1-fraud/` |
| E1-suppression | E | Suppression/abandonment/overlooked research claims tested against records; hidden-cure narrative | `team-work/E1-suppression/` |
| F1-public-funding | F | NCI/NIH appropriations vs industry R&D, NIH-contribution analyses, public→private cases, Bayh-Dole/march-in | `team-work/F1-public-funding/` |

## Wave 2 — independent verification (Team G), delegation deleg_e913dfa7

| Lane | Claims | Scope | Result |
|------|--------|-------|--------|
| G1-verify | V1–V5 | Trial results reporting, timeliness, FDA enforcement, endpoint switching (Florez), bevacizumab 2011 | 4 VERIFIED, 1 PARTIALLY-VERIFIED |
| G2-verify | V6–V9 | Keytruda revenue, patent expiry / Orange Book, CMS Part B, NCI appropriations | 4 VERIFIED |
| G3-verify | V10–V12, V14 | Development cost (DiMasi, Wouters), NIH 210 NMEs, Xtandi march-in, launch price/ICER | 2 VERIFIED, 2 PARTIALLY-VERIFIED |
| G4-verify | V15–V19 | Cochrane sponsorship review, Dana-Farber 2024, Potti/DOJ, Bik 2016, oncology payments | 5 VERIFIED |
| G5-verify | V20–V25 | CAPP2, survival gain at approval, precision-oncology share, CheckMate 067, ADAURA, RTOG 0825 | 5 VERIFIED, 1 PARTIALLY-VERIFIED |

Totals: 24 claims → 20 VERIFIED, 4 PARTIALLY-VERIFIED, 0 CONTRADICTED. Each lane wrote
`verification.md` and `verification.json` in `team-work/G*-verify/`; verdicts applied to the
findings database by `scripts/apply_verification.py` and summarised in `reports/verified-cases.md`.

## Rules

- No lane edits another lane's files, `data/`, `research/` or the root documents.
- Parent consolidates: `scripts/aggregate_findings.py` → `data/findings.csv|json`.
- Parent verifies before publishing: every claim that survives into `FINDINGS.md` or `report.md`
  either has a primary URL the parent opened, or is explicitly marked unverified.
