import logging
from typing import List
from agents.research.models import RetrievedDocument

logger = logging.getLogger("trust_framework")

class DuplicateRemoval:
    """Submodule 5: Removes duplicate documents or overlapping paragraph strings."""
    def __init__(self, jaccard_threshold: float = 0.75):
        self.jaccard_threshold = jaccard_threshold
        self.removed_count = 0

    def remove_duplicates(self, documents: List[RetrievedDocument]) -> List[RetrievedDocument]:
        self.removed_count = 0
        unique_docs = []
        
        for doc in documents:
            is_dup = False
            for u_doc in unique_docs:
                if self._compute_jaccard(doc.content, u_doc.content) > self.jaccard_threshold:
                    is_dup = True
                    self.removed_count += 1
                    logger.debug(f"DuplicateRemoval: Filtering redundant document {doc.id} (matches {u_doc.id})")
                    break
            if not is_dup:
                unique_docs.append(doc)
                
        logger.info(f"DuplicateRemoval: Deduplicated documents. Retained: {len(unique_docs)} | Removed: {self.removed_count}")
        return unique_docs

    def _compute_jaccard(self, text_a: str, text_b: str) -> float:
        # Check direct substring containment
        text_a_clean = "".join(c for c in text_a.lower() if c.isalnum())
        text_b_clean = "".join(c for c in text_b.lower() if c.isalnum())
        if text_a_clean in text_b_clean or text_b_clean in text_a_clean:
            return 1.0

        # Word-level tokens
        set_a_words = set(text_a.lower().split())
        set_b_words = set(text_b.lower().split())
        
        # Character 3-grams to catch close spelling/spacing matches
        set_a_chars = set(text_a.lower()[i:i+3] for i in range(len(text_a) - 2))
        set_b_chars = set(text_b.lower()[i:i+3] for i in range(len(text_b) - 2))
        
        if not set_a_words or not set_b_words:
            return 0.0
            
        # Word Jaccard
        word_intersection = set_a_words.intersection(set_b_words)
        word_union = set_a_words.union(set_b_words)
        word_jaccard = len(word_intersection) / len(word_union)
        
        # Character 3-gram Jaccard
        if set_a_chars and set_b_chars:
            char_intersection = set_a_chars.intersection(set_b_chars)
            char_union = set_a_chars.union(set_b_chars)
            char_jaccard = len(char_intersection) / len(char_union)
        else:
            char_jaccard = 0.0
            
        # Overlap coefficient (containment Jaccard)
        overlap = len(word_intersection) / min(len(set_a_words), len(set_b_words))
            
        # Return maximum similarity representation
        return max(word_jaccard, char_jaccard, overlap)
