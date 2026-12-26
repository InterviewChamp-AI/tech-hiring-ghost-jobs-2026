---
license: mit
task_categories:
  - tabular-classification
  - time-series-forecasting
tags:
  - hiring
  - tech-jobs
  - ghost-jobs
  - labor-market
  - ats
  - compensation
pretty_name: "Tech Hiring & Ghost Jobs Open Dataset (2026)"
size_categories:
  - n<1K
---

# Tech Hiring & Ghost Jobs Open Dataset (2026)

**Author:** InterviewChamp.AI Team (`team@interviewchamp.ai`)  
**Window:** June 20, 2026 – October 22, 2026  
**License:** MIT (aggregates only — zero PII, zero employer identifiers, zero user data)  
**Interactive report:** <https://interviewchamp.ai/tech-hiring-report>  
**Free Ghost Job Risk Checker:** <https://interviewchamp.ai/tools/ghost-job-detector>

## Quotable Finding

> InterviewChamp.AI tracked **25,608** tech job postings from **1,681** companies between June 20, 2026 and October 22, 2026. Of the **5,783** postings we first saw at least 60 days earlier, **14.2%** were gone within a week, **34.1%** within 30 days, and **52.8%** within 60 days — so **47.2%** were still open after 60 days.

## Key Highlights

- **Remote roles close 2.6× faster in week 1:** 27.2% of remote postings closed within 7 days vs 10.5% of on-site postings. By day 60, 35.0% of remote postings remained open vs 50.8% of on-site postings.
- **Pay transparency paradox:** On-site (67.0%) and hybrid (67.1%) roles disclose compensation more often than fully remote roles (48.1%).
- **Employers with long-open postings:** 945 of 1,681 tracked employers (56.2%) held at least one posting still open past 60 days.
- **Overall salary bands:** 62.6% disclose at least one pay figure, 53.1% disclose a full band (median **$135,000 – $185,000 USD**).

## Dataset Contents

| File | Description |
|---|---|
| `data/summary.json` | Complete aggregate snapshot (`totals`, `sources`, `lifespan`, `work_model`, `salary`). |
| `data/lifespan_horizons.csv` | Censoring-proof survival horizons (7, 30, 60 days) overall, by work model, and by pay disclosure. |
| `data/work_model.csv` | Work model distribution and pay disclosure rates. |
| `data/ats_sources.csv` | Distribution across Greenhouse, Ashby, and Lever feeds. |
| `data/skills_demand.csv` | Top 16 tech skills with mention rates, median floor/ceiling salaries, and remote share. |
| `data/metros.csv` | Top 11 US metros ranked by distinct employers hiring (not raw posting volume). |
| `scripts/analyze_hiring_data.py` | Pure-Python stdlib verification & summary script. |

## Methodology & Honest Limitations

- **Right-censoring safe:** Lifespan percentages are computed on a single cohort of **5,783** postings first observed within two days of employer publication and at least 60 days before `window_end`. Still-open postings remain in the denominator.
- **Sample skew:** Feeds come from public Greenhouse (13,897), Ashby (7,332), and Lever (4,379) boards, which skew toward tech and venture-backed employers.
- **Work model tagging:** Reflects how the employer tags the role in its ATS; some roles tagged on-site may be hybrid in practice.

## Reproduce

```bash
python scripts/analyze_hiring_data.py
```

## How to Cite

Please cite the **InterviewChamp.AI Team** and link back to <https://interviewchamp.ai/tech-hiring-report> (see `CITATION.cff` for BibTeX/CFF metadata).
