---
task: "analyze-crawl"
order: 2
agent: crawler
input: "output/crawl-export/ (reports from Step 02) or a user-provided Screaming Frog CSV"
output: "output/crawl-issues.md"
---

# Task: Crawl Analysis and Error Classification

## Process

1. **Load the exports** from `output/crawl-export/` (or the CSV provided by the user).

2. **Work through the Technical Error Checklist** (from `crawler.custom.md`), flagging what exists:
   - **P1 (critical):** important pages blocked (robots/noindex), 5xx at scale, a site that is not
     indexable, broken HTTPS/expired cert.
   - **P2 (high):** 4xx on URLs with backlinks, redirect chains (3+), canonical pointing to the wrong
     place, duplicates without a canonical, an outdated/erroring XML sitemap.
   - **P3 (medium):** duplicate or missing titles/meta, images without alt text, broken internal
     links, missing/multiple H1.
   - **P4 (backlog):** unfriendly URLs, unmanaged parameters, pagination.

3. **Contextualize each error with business value** — volume with context, not a bare number:
   > "342 images without alt text — 47 of them on product pages that rank for commercial
   > keywords. Prioritize those 47."

4. **Crawl budget (sites 10k+ pages):** identify parameters generating duplication, uncontrolled
   faceted navigation, pages accidentally removed from the crawl.

5. **Cross-reference 4xx with inlinks** (bulk export) to find which 4xx have internal/external links
   pointing to them — those move up in priority.

6. **Consolidate** into `output/crawl-issues.md`, grouped by priority, each error with affected
   pages, impact, and 2–3 example URLs.

## Output Format

```yaml
type: crawl_analysis
domain: "https://domain.com"
issues:
  P1:
    - error: "[error]"
      pages_affected: 0
      impact: "[why it matters to the business]"
      examples: ["url1", "url2"]
  P2: [...]
  P3: [...]
  P4: [...]
crawl_budget_notes: "[parameters, faceted nav, duplication]"
```

## Output Example

```markdown
## Critical Errors (P1)

| Error | Pages | Impact | Examples |
|---|---|---|---|
| Category pages with accidental `noindex` | 12 | Commercial categories out of the index — direct loss of organic traffic | /cat/sneakers, /cat/running |

## High Errors (P2)

| Error | Pages | Impact | Examples |
|---|---|---|---|
| 4xx with backlinks | 9 | Wasted link equity; 9 URLs returning 404 receive external backlinks | /old-product-x (5 ref. domains) |
| Redirect chains 3+ | 47 | Equity dilution and crawl budget | /a → /b → /c → /d |

## Crawl Budget
The `?sort=` parameter generates 1,400 indexable duplicate URLs — recommend a canonical + a rule in GSC.
```

## Quality Criteria

- [ ] Every error has a page count + business impact (not just the number)
- [ ] Errors grouped by priority P1–P4 (never a single table without prioritization)
- [ ] 4xx cross-referenced with inlinks/backlinks
- [ ] Crawl budget assessed on large sites
- [ ] Real example URLs per error

## Veto Conditions

- Listing all errors in one giant table without prioritization → reorganize by P1–P4
- Recommending blocking pages in robots.txt without assessing business value → review
