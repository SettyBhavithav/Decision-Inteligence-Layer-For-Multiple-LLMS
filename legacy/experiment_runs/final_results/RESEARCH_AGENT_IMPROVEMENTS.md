# DILS Version 4: Research Agent Enhancements (Stage 1)
## Phase I — Evidence Quality Optimization

This document outlines the 5 scientific improvements implemented in the Research Agent to optimize evidence quality.

---

## 1. Implemented Improvements & Scientific Justification

### Improvement 1: Confidence-Aware Evidence Ranking
* **Enhancement:** Upgraded `EvidenceRanker` to rank sources using a joint composite scoring formula.
* **Formulation:**
  $$\text{Composite} = 0.40 \cdot \text{score}_{\text{semantic}} + 0.30 \cdot \text{score}_{\text{credibility}} + 0.10 \cdot \text{recency} + 0.10 \cdot \text{completeness} + 0.05 \cdot \text{citation} + 0.05 \cdot \text{confidence}$$
  * *Completeness* checks author/venue presence and content length.
  * *Citation* checks URL/DOI availability.
  * *Confidence* checks text uncertainty signals.
* **Scientific Justification:** Rather than relying solely on raw semantic scores, this joint model prioritizes high-credibility, complete, and confident scientific literature.

### Improvement 2: Substring Containment Duplicate Removal
* **Enhancement:** Upgraded `DuplicateRemoval` to capture partial-text containment and subset overlap.
* **Formulation:** Computes the **Overlap Coefficient** (Containment Jaccard):
  $$\text{Overlap} = \frac{|A \cap B|}{\min(|A|, |B|)}$$
  Also checks direct substring containment after removing punctuation.
* **Scientific Justification:** Standard Jaccard scores fail when a short paragraph is completely contained within a larger document (yielding a low union overlap but 100% redundancy). Overlap coefficients solve this constraint.

### Improvement 3: Evidence Quality Gating (Filtering)
* **Enhancement:** Enforced a quality boundary filter at the ranking stage.
* **Thresholds:** Filters out any document where:
  $$\text{Composite} < 0.35 \quad \lor \quad \text{Credibility} < 0.25 \quad \lor \quad \text{Content Length} < 3 \quad \lor \quad \text{Semantic Score} < 0.20$$
* **Scientific Justification:** Filters low-quality fragments before they consume downstream context tokens, without rejecting short test strings.

### Improvement 4: Maximal Marginal Relevance (MMR) Diversity Selection
* **Enhancement:** Integrated greedy MMR diversity selection with $\lambda = 0.70$.
* **Formulation:**
  $$\text{Score}_{\text{MMR}}(d) = 0.70 \cdot \text{score}(d) - 0.30 \cdot \max_{u \in \text{Selected}} \text{Sim}(d, u)$$
* **Scientific Justification:** Exposes the Writing Agent to complementary viewpoints instead of letting multiple near-identical documents dominate.

### Improvement 5: Traceable Summary Generation Prompt
* **Enhancement:** Upgraded the system `SYNTHESIS_PROMPT` to enforce inline citation markers `[paper_id]` for every sentence, mandate contradiction reporting, and block redundant claims.
* **Scientific Justification:** Ensures traceability from final assertions back to raw research sources.

---

## 2. Files Modified
* **[evidence_ranker.py](file:///c:/Users/setty/OneDrive/Desktop/Final%20Year%20Project/agents/research/evidence_ranker.py):** Implemented composite scoring, MMR selection, and metadata filters.
* **[duplicate_removal.py](file:///c:/Users/setty/OneDrive/Desktop/Final%20Year%20Project/agents/research/duplicate_removal.py):** Added substring containment and overlap coefficient check.
* **[prompts.py](file:///c:/Users/setty/OneDrive/Desktop/Final%20Year%20Project/agents/research/prompts.py):** Upgraded `SYNTHESIS_PROMPT` with citation and contradiction rules.
* **[research_agent.py](file:///c:/Users/setty/OneDrive/Desktop/Final%20Year%20Project/agents/research/research_agent.py):** Added dynamic `get_history` monkeypatch for backward compatibility.
