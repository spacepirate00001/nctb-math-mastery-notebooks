---
name: github-research-journaler
description: Maintain complete GitHub provenance by updating JOURNAL.md, ROADMAP.md, and sources/source_registry.json at every milestone and pushing clean commits.
---
# GitHub Research Journaler

Use this skill to keep the public GitHub repository `spacepirate00001/nctb-math-mastery-notebooks` an auditable, open-source research journal.

## Workflow
1. Record every data-harvesting batch, source URL, and tutor video in `sources/source_registry.json`.
2. Append dated entries to `JOURNAL.md` detailing:
   - What sources were inspected and what was accepted/rejected.
   - Scoring thresholds and Tier allocations.
   - Tutor pedagogy insights adopted.
   - SymPy verification totals and any caught errors.
   - EGM Goldfish audit findings and exact fixes applied.
   - Print layout / PDF page-count metrics.
3. Check off completed milestones in `ROADMAP.md`.
4. Commit with clear conventional messages (`feat:`, `docs:`, `verify:`, `fix:`) and push to `origin main`.