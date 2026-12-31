# VERIFICATION BRIEF (Team G, wave 2)

You are an independent verifier. Your job is to try to **break** the claims in your claims file.
You did not gather them; do not assume they are right. Re-derive each one from the primary record
yourself and say what you found.

## Rules

1. Open the primary record yourself (Publisher page, Crossref/OpenAlex metadata, ClinicalTrials.gov
   v2 API, SEC filing, agency page). Do **not** cite the originating lane's report as evidence.
2. For each claim give one verdict:
   - `VERIFIED` — the primary record states the same fact, to the same precision.
   - `PARTIALLY-VERIFIED` — the direction/number is right but a qualification, date, unit or scope
     is wrong or overstated.
   - `NOT-VERIFIED` — you could not reach a record that establishes it (say what you tried).
   - `CONTRADICTED` — a primary record says otherwise.
3. Record a confidence (HIGH/MEDIUM/LOW) for your verdict and the exact artifact (quote, field).
4. Search for corrections, retractions, or later updates that change the claim.
5. Ask for the alternative explanation: what else would produce this number? Is the comparison fair?
   (e.g. registry counts include exempt trials; costs are self-reported; a percentage is of a
   subgroup.) If the claim omits a caveat the record carries, say so and mark PARTIALLY-VERIFIED.
6. Work fast: 3-5 claims per lane, ~10 minutes. Write the file after your first claim, then update.

## Output (write to your lane directory)

`verification.md` — one section per claim, with:

```
### <claim id>
- verdict: VERIFIED | PARTIALLY-VERIFIED | NOT-VERIFIED | CONTRADICTED
- confidence: HIGH | MEDIUM | LOW
- primary record checked: <URL> (accessed 2026-12-31)
- what the record says: <quote or field value>
- what is wrong or overstated in the claim: <...or "nothing">
- corrections / updates found: <...or none>
- alternative explanation: <...>
- suggested corrected claim text (one or two sentences)
```

`verification.json` — array of objects with keys: `claim_id`, `verdict`, `confidence`,
`record_url`, `record_says`, `problem_with_claim`, `corrections_or_updates`,
`alternative_explanation`, `corrected_claim_text`.

Return a summary of at most 300 words: how many of your claims VERIFIED, PARTIALLY, NOT-VERIFIED,
CONTRADICTED; the single most important correction; the path to your two files.
