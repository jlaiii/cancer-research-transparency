# Next steps

Ordered by value per unit of work. Each names the finding it would extend.

1. **Classify the 13,086-trial set by FDAAA applicability** (extends `B1-LTR-001`). Pull drug
   names, US site addresses and phase from the v2 records; flag trials that require an IND and a
   US site. Report both the raw and applicable-only missing-results share. Turns a registry
   statistic into an enforcement estimate.
2. **Publish-vs-registry gap at scale** (extends `B1-LTR-006`). For a random sample of 300 of the
   8,620, search PubMed by title and NCT number; estimate the share with a journal publication but
   no registry results. Six names exist; the rate does not.
3. **A 2025 precision-oncology beneficiary estimate** (extends `C1-LTR-009/010`). Repeat the
   Marquart/Haslam method with 2023–2025 approvals and observed (not label) response rates.
4. **Confirmatory-trial timing and outcome for accelerated approvals** (extends `B2-LTR-009`).
   Track all 129 indications to their confirmatory readout: time from approval to readout, OS
   effect, withdrawal.
5. **Animal-to-human concordance, done properly** (extends `C3-LTR-012`). A pre-registered study
   matching preclinical cancer papers to the first human trial for the same target.
6. **Cost of development from filings** (extends `C2-001/002`). Use 10-K pipeline disclosures and
   discontinued programmes to build an independent estimate.
7. **Conflict effect on guideline recommendations** (extends `A2-LTR-006`). Panel FCOI prevalence
   is known; whether recommendations track it is not.
8. **Publish a machine-readable snapshot** of `data/findings.csv` with a schema file and a release
   tag so downstream users can cite a version.

## What not to do next

- Do not expand the "suppressed cure" lane: the named claims were tested and the records are
  negative. More searching would be confirmation work, not evidence work.
- Do not add more single-case fraud narratives: the literature-level rate (3.8% image duplication;
  fraud stated in 28.4% of retractions) is the more useful quantity.
