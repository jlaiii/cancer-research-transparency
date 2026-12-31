# SHARED BRIEF — Cancer Research Transparency & Pharmaceutical Accountability investigation

**Read this fully before your first tool call. It is the contract for every lane.**

## The question the whole project is answering

What does the evidence actually show about: how cancer research is funded; whether commercial
incentives influence research priorities, trial design, publication and pricing; whether
unfavourable trials go unpublished; whether promising treatments are suppressed or overlooked;
and how much fabrication/manipulation exists in the cancer literature.

**Premises you must NOT adopt:** that there is a hidden cure; that companies are deliberately
preventing cures; that high prices prove misconduct; that a COI proves a distorted result.
Equally, do not adopt the industry line that everything is fine. Test both. Absence of evidence
is a finding — say so.

## Non-negotiable evidence rules

1. Every claim needs a URL you actually fetched. No URL → no claim → mark UNVERIFIED or drop it.
2. Never invent a statistic, date, quotation, DOI, NCT number or finding id. If a fetch fails,
   record the failure with the exact HTTP status/error and move on.
3. A press release, blog, news article or Wikipedia is a POINTER, not evidence. Chase it to the
   primary record (paper, filing, registry entry, notice, database).
4. Grade what you found: `CONFIRMED` (primary record + independent corroboration), `SUPPORTED`
   (multiple credible secondary sources / one primary record, not independently corroborated),
   `UNRESOLVED` (incomplete or contradictory), `DISPROVEN` (allegation tested and not supported).
   Confidence: HIGH / MEDIUM / LOW.
5. Distinguish: documented misconduct / conflict of interest / poor methodology / failed treatment /
   commercial decision / deliberate suppression / unsupported conspiracy claim. Most of what you
   see will be one of the middle four, not misconduct. Label precisely.
6. Do not accuse a named company or person of misconduct unless a primary record establishes it
   (retraction notice, court filing, regulator letter, settlement, regulator's findings).
7. If two sources disagree, report both and say why they disagree.

## Output contract (disk-first — this is the deliverable)

Write to your lane directory (given in your task). Four files:

```
<lane-dir>/report.md      Markdown narrative, 1200-2500 words, with [S#] source ids
<lane-dir>/sources.md     source index rows, table format below
<lane-dir>/findings.json  JSON array of finding objects (schema below)
<lane-dir>/notes.md       dead ends, blocked fetches, what you could not verify, your next 3 questions
```

`<lane-dir>/sources.md` rows (append as you read, not at the end):

| ID | URL | Publisher | Date | What it evidences | Accessed | Status |
|----|-----|-----------|------|-------------------|----------|--------|
| S1 | https://... | NEJM | 2015-05-21 | OS HR ... | 2026-12-31 | verified / partial / blocked |

`<lane-dir>/findings.json` = JSON array of objects with EXACTLY these keys (empty string or
"none found" when not applicable — never omit a key):

```json
{
  "finding_id": "LANE-LTR-NNN",
  "topic": "one of: pharmaceutical-economics | clinical-trial-transparency | treatment-effectiveness | scientific-integrity | unpublished-research | public-funding",
  "claim": "one sentence, the finding as a claim",
  "source_url": "https:// primary source you fetched",
  "doi_or_nct": "10.xxxx/... or NCT01234567 or SEC accession / empty string",
  "publication_date": "YYYY-MM-DD or YYYY-MM or empty string",
  "sponsor": "trial/study sponsor or 'n/a'",
  "financial_conflicts": "the disclosed funding/COI text, verbatim where possible, or 'none identified'",
  "main_finding": "2-3 sentences of what the record shows",
  "supporting_evidence": "the specific artifact: quote, number, table, notice text",
  "contradicting_evidence": "what argues against it, or 'none identified'",
  "independent_verification": "what a second, independent source or record confirms, or 'single source only'",
  "confidence": "HIGH | MEDIUM | LOW",
  "status": "CONFIRMED | SUPPORTED | UNRESOLVED | DISPROVEN",
  "category": "documented-misconduct | conflict-of-interest | poor-methodology | failed-treatment | commercial-decision | deliberate-suppression | unsupported-conspiracy | structural-fact"
}
```

Findings that are `DISPROVEN` are valuable — include the myth, and what the record actually says.

## Working API recipes (all verified to work from this box, 2026-12-31)

Always `curl -s --max-time 25` and pipe to `python3 -c "import sys,json; ..."` to trim.

**ClinicalTrials.gov API v2** (no key):
- Search: `https://clinicaltrials.gov/api/v2/studies?query.term=TERM&pageSize=50&fields=NCTId,BriefTitle,OverallStatus,StartDate,CompletionDate,LeadSponsorName,HasResults`
- One trial, everything: `https://clinicaltrials.gov/api/v2/studies/NCT01234567` (JSON; protocolSection,
  resultsSection, derivedSection.hasResults, hasResults). Large (~1-5 MB) — pipe through python
  and print only `protocolSection.outcomesModule`, `protocolSection.statusModule`,
  `protocolSection.sponsorCollaboratorsModule`, `resultsSection.outcomeMeasuresModule` titles.
- Field filter: `&fields=NCTId,BriefTitle,OverallStatus,HasResults,LeadSponsorName,PrimaryCompletionDate,EnrollmentCount`
- Note: v2 has NO "results not posted" filter. To test a trial: fetch it and check
  `hasResults` and `statusModule.resultsFirstPostDateStruct`. Registry rule (FDAAA 801 / 42 CFR
  Part 11): results due within 1 year of primary completion date for applicable trials.

**Crossref** (be polite, 1 req/sec, send a User-Agent):
- `https://api.crossref.org/works/<DOI>` → title, dates, container, `is-referenced-by-count`,
  `update-to` / `updated-by` (retraction/correction relations), `relation`, `funder`.
- Retraction search: `https://api.crossref.org/works?filter=update-type:retraction,from-pub-date:2020-01-01&query.bibliographic=cancer&rows=20&select=DOI,title,published,update-to`

**OpenAlex** (fast, carries `is_retracted`):
- `https://api.openalex.org/works/doi:<DOI>` → `is_retracted`, `cited_by_count`, `grants`.
- Batch: `https://api.openalex.org/works?filter=doi:10.1/a|10.2/b&per-page=50&select=id,doi,title,is_retracted,cited_by_count,publication_year`
- Retracted + cancer topic: `https://api.openalex.org/works?filter=is_retracted:true,title.search:cancer&per-page=25`

**PubMed / NCBI E-utilities** (no key, 3 req/sec):
- `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=TERM&retmode=json&retmax=20`
- then `esummary.fcgi?db=pubmed&id=IDS&retmode=json` (title, journal, pubdate, pubtype incl. Retraction)

**Retraction Watch database** (public CSV mirror, 40k+ rows):
- `https://api.retractionwatch.com/` is NOT a public JSON API. Instead try the Crossref-hosted
  RW data (`https://api.crossref.org/works?filter=update-type:retraction`) or the public CSV at
  `https://gitlab.com/crossref/retraction-watch-data/-/raw/main/retractionwatch.csv` (large, ~50MB —
  stream with curl and grep, do not load whole). Retraction Watch site pages may block bots —
  record it if so.

**SEC EDGAR** (requires a descriptive User-Agent with email):
- Full-text search UI JSON: `https://efts.sec.gov/LATEST/search-index?q=%22KEYTRUDA%22&forms=10-K`
  → returns JSON hits. Simpler: company filings index
  `https://data.sec.gov/submissions/CIK##########.json` (10-digit zero-padded CIK) →
  `filings.recent` (form, accessionNumber, filingDate). Then
  `https://www.sec.gov/Archives/edgar/data/<CIK>/<accession-no-dashes>/<accession>-index.htm`
  and the 10-K's `R` exhibit or the htm file. Company facts (XBRL, revenue tags):
  `https://data.sec.gov/api/xbrl/companyconcept/CIK##########/us-gaap/Revenues.json`
- CIKs: Merck 310158, Bristol-Myers Squibb 14272, Roche (not SEC — Swiss; use Roche annual report
  or FDA/company press release), Eli Lilly 59478, AstraZeneca (ADR, not 10-K filer), Novartis
  (not SEC filer), Pfizer 78003, Johnson & Johnson 200406, AbbVie 1551152, Amgen 318154,
  Moderna 1682852.
- Alternative for drug-level revenue: company annual reports / press releases (investor pages).
  Drug-level sales are usually in the 10-K "Results of Operations" text, not XBRL tags.

**NIH RePORTER** (POST JSON):
```bash
curl -s -m 25 -X POST "https://api.reporter.nih.gov/v2/projects/search" \
 -H "Content-Type: application/json" \
 -d '{"criteria":{"fiscal_years":[2024],"text_search":"cancer immunotherapy"},"include_fields":["ProjectNum","ProjectTitle","FiscalYear","AwardAmount","Organization","PrincipalInvestigators"],"offset":0,"limit":5}'
```
`meta.total` gives the count for that criteria — use it for "how many NCI awards mention X".

**Wayback** (for what a page said on a date): `https://archive.org/wayback/available?url=<URL>&timestamp=YYYYMMDD`

**FDA**: openFDA API `https://api.fda.gov/drug/drugsfda.json?search=...`, drugs@FDA pages,
access data `https://www.accessdata.fda.gov/scripts/cder/daf/`. FDA oncology approval notices and
withdrawal notices are on fda.gov; press releases give dates.

**CMS**: `https://data.cms.gov/data.json` lists datasets; Part B drug spending dataset
(Medicare Part B Spending by Drug) is the key one for oncology drug spend.

## Budget and style

- You have ~10 minutes of wall clock and a bounded tool-call budget. **Write `report.md` and
  `findings.json` early (after your first 2-3 verified findings) and then update them** — a stub
  that exists beats a perfect report that was never written.
- 4-6 focused questions, not 12. Prioritise the ones that change the project's conclusions.
- Prefer depth on 3 solid findings over breadth on 20 shallow ones. Target 4-8 findings in
  `findings.json`, all traceable.
- Print only what you need from API responses — do not dump megabytes into context.
- Do not write anywhere outside your lane directory. Do not touch `/root/research/<other>`.

## Final answer format (your returned summary, ~400 words max)

Return: lane name; number of findings and their statuses; the 3 most important findings each in
one line with its status; the biggest surprise; what you could NOT verify; the report path.
