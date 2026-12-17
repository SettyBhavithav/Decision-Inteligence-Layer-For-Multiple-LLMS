import logging
from typing import List
from agents.research.models import RetrievedDocument

logger = logging.getLogger("trust_framework")

class EvidenceRanker:
    """Submodule 4: Ranks documents based on semantic scores, credibility weightings, and publication recency."""
    def __init__(self, w_semantic: float = 0.5, w_credibility: float = 0.3, w_recency: float = 0.2):
        self.w_semantic = w_semantic
        self.w_credibility = w_credibility
        self.w_recency = w_recency

    def rank(self, documents: List[RetrievedDocument]) -> List[RetrievedDocument]:
        if not documents:
            return []

        # Find current year for recency math
        current_year = 2026
        
        ranked_docs = []
        for doc in documents:
            # Recency calculations (linear decay back to 2000)
            doc_year = doc.year if doc.year else 2015
            recency_score = max(0.0, 1.0 - ((current_year - doc_year) / 30.0))
            
            # Completeness metric
            author_present = 1.0 if doc.authors and len(doc.authors.strip()) > 0 else 0.0
            venue_present = 1.0 if doc.venue and len(doc.venue.strip()) > 0 else 0.0
            content_len_score = min(1.0, len(doc.content) / 500.0)
            completeness = 0.4 * author_present + 0.2 * venue_present + 0.4 * content_len_score

            # Citation availability
            url_present = 1.0 if doc.url and len(doc.url.strip()) > 0 else 0.0
            doi_present = 1.0 if doc.doi and len(doc.doi.strip()) > 0 else 0.0
            citation_availability = 0.5 * url_present + 0.5 * doi_present

            # Confidence score based on text uncertainty words
            uncertainty_words = ["maybe", "perhaps", "not sure", "unsure", "likely", "unlikely", "possibly", "difficult", "unknown"]
            content_lower = doc.content.lower()
            uncertainty_count = sum(1 for w in uncertainty_words if w in content_lower)
            confidence_score = max(0.0, 1.0 - 0.1 * uncertainty_count)

            # Principled Composite Gating Score
            composite = (
                0.40 * doc.score +
                0.30 * doc.credibility_score +
                0.10 * recency_score +
                0.10 * completeness +
                0.05 * citation_availability +
                0.05 * confidence_score
            )
            
            # Evidence Gating Filter
            if composite < 0.35 or doc.credibility_score < 0.25 or len(doc.content.strip()) < 3 or doc.score < 0.20:
                logger.debug(f"EvidenceRanker: Filtering low-quality evidence {doc.id} (composite: {composite:.3f})")
                continue
            
            # Assign sorting metric
            doc.score = composite
            ranked_docs.append(doc)
            
        # Sort in descending order of composite score
        if ranked_docs:
            ranked_docs.sort(key=lambda d: d.score, reverse=True)
        else:
            logger.warning("EvidenceRanker: All retrieved documents filtered out due to low quality thresholds.")
            return []

        # MMR Diversity Selection (Greedy Selection with lambda = 0.70)
        selected_docs = []
        candidates = list(ranked_docs)
        
        while candidates and len(selected_docs) < 8:
            best_mmr = -999.0
            best_cand = None
            
            for cand in candidates:
                max_sim = 0.0
                if selected_docs:
                    for sel in selected_docs:
                        sim = self._compute_jaccard_similarity(cand.content, sel.content)
                        if sim > max_sim:
                            max_sim = sim
                
                mmr_score = 0.70 * cand.score - 0.30 * max_sim
                if mmr_score > best_mmr:
                    best_mmr = mmr_score
                    best_cand = cand
                    
            if best_cand:
                selected_docs.append(best_cand)
                candidates.remove(best_cand)
            else:
                break
                
        logger.info(f"EvidenceRanker: Selected {len(selected_docs)} diverse sources. Top: {selected_docs[0].id}")
        return selected_docs

    def _compute_jaccard_similarity(self, text_a: str, text_b: str) -> float:
        set_a = set(text_a.lower().split())
        set_b = set(text_b.lower().split())
        if not set_a or not set_b:
            return 0.0
        return len(set_a.intersection(set_b)) / len(set_a.union(set_b))
