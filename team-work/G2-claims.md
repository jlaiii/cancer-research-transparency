# Claims to verify — G2 (company economics, pricing data, public funding)

Read `00_VERIFY_BRIEF.md` first. Verify these four claims from primary records, independently.

## V6 — A1-PHARMA-001: Keytruda revenue
Claim: "Keytruda (pembrolizumab) produced $29,482 million of Merck's $64,168 million FY2024
revenue (45.9%), rising to $31,641 million of $65,011 million (48.7%) in FY2025."
Test: Merck & Co. (CIK 0000310158) latest 10-K on SEC EDGAR
(`https://data.sec.gov/submissions/CIK0000310158.json`, then the filing index / htm). Find the
sentence in the 10-K that gives Keytruda sales and total revenue. Record the accession number,
filing date and the exact quote. Check the FY2025 figure too (Merck's FY2025 10-K or 8-K).

## V7 — A1-PHARMA-005: Keytruda patent expiry and Orange Book
Claim: "Merck discloses that Keytruda's US compound patent expires in December 2028 (EU 2031),
and because Keytruda is a biologic it has no Orange Book patent listing — the FDA Orange Book
contains zero rows for pembrolizumab, nivolumab, atezolizumab or durvalumab."
Test: find the patent-expiry sentence in Merck's 10-K (search the filing text for "2028" and
"patent"). Then check the FDA Orange Book (or the openFDA `drug/drugsfda` / Orange Book dataset)
for pembrolizumab — does any patent row exist? Confirm the structural claim that biologics are
licensed under BLA/PHSA and not listed in the Orange Book (FDA page or 21 CFR 314.53 scope).
This matters because "patent thicket" claims are made about small molecules, not biologics.

## V8 — A1-PHARMA-008: CMS Part B spending on Keytruda
Claim: "CMS reports $5.99 billion of Medicare Part B spending on Keytruda in 2024 for 75,361
beneficiaries, an average sales price of $56.98 per mg, with Darzalex Faspro $2.53bn and Opdivo
$1.93bn."
Test: CMS Medicare Part B Spending by Drug dataset (data.cms.gov, dataset "Medicare Part B
Spending by Drug"; there is a JSON API and a downloadable CSV). Look up HCPCS J9271 (pembrolizumab)
for 2024. Record total spending, beneficiary count, and ASP per unit. If the 2024 dataset is not
reachable, use the most recent year available and say which.

## V9 — F1-PUB-001: NCI and NIH appropriations
Claim: "NCI's appropriation was $7.224 billion in FY2025 and $7.352 billion in FY2026, equal to
14.9% and 15.0% of the NIH total of $48.500 billion and $48.993 billion."
Test: NIH Office of Budget appropriations history table
(`https://officeofbudget.od.nih.gov/approxro.html` or the FY appropriations history Excel/PDF) and
the NCI budget fact page. Verify each number and the fiscal year. Confirm which public law
(P.L. 119-4, P.L. 119-75 were cited) and whether these are enacted or requested figures.
