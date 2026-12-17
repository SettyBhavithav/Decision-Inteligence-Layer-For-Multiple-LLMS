import logging
from typing import List, Dict, Any

logger = logging.getLogger("trust_framework")

class DuplicateCitationChecker:
    """Submodule 4: Filters out duplicate citations based on source ID or DOI."""
    def __init__(self):
        self.duplicate_count = 0

    def remove_duplicates(self, references: List[Any]) -> List[Any]:
        self.duplicate_count = 0
        unique_refs = []
        seen_ids = set()
        seen_dois = set()
        
        for ref in references:
            if isinstance(ref, dict):
                ref_id = ref.get("id") or ref.get("matched_source_id")
                doi = ref.get("doi")
            else:
                ref_id = getattr(ref, "matched_source_id", getattr(ref, "id", None))
                doi = getattr(ref, "doi", None)
                
            is_dup = False
            if ref_id and ref_id in seen_ids:
                is_dup = True
            elif doi and doi in seen_dois:
                is_dup = True
                
            if is_dup:
                self.duplicate_count += 1
            else:
                if ref_id:
                    seen_ids.add(ref_id)
                if doi:
                    seen_dois.add(doi)
                unique_refs.append(ref)
                
        logger.info(f"DuplicateCitationChecker: Screened references. Retained: {len(unique_refs)} | Duplicates: {self.duplicate_count}")
        return unique_refs
