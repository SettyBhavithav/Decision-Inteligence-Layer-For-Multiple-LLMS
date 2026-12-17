import logging
from typing import List, Dict, Any
from agents.verification.models import VerificationIssue

logger = logging.getLogger("trust_framework")

class CitationVerifier:
    """Submodule 5: Verifies citation alignments and flags missing references."""
    def __init__(self):
        pass

    def verify_citations(self, text: str, bibliography: List[Dict[str, Any]]) -> List[VerificationIssue]:
        issues = []
        import re
        
        # Skip citation verification for pre-citation drafts (before CitationAgent has appended bibliography)
        if "## References" not in text:
            logger.info("CitationVerifier: No '## References' section found. Skipping citation verification for pre-citation draft.")
            return []
            
        # Initialize seen_keys from the passed bibliography package
        seen_keys = {entry.get("key") if isinstance(entry, dict) else getattr(entry, "key", "") 
                     for entry in bibliography}
                     
        # Separate body text from references section to extract keys and avoid matching bibliography items
        body_text = text
        parts = text.split("## References", 1)
        body_text = parts[0]
        ref_keys = re.findall(r'^\s*\[(\d+)\]', parts[1], re.MULTILINE)
        seen_keys.update([f"[{k}]" for k in ref_keys])
            
        citation_indices = re.findall(r'\[(\d+)\]', body_text)
                     
        for idx in set(citation_indices):
            key = f"[{idx}]"
            # Exclude standard headers or formatting items
            if key not in seen_keys:
                issues.append(VerificationIssue(
                    description=f"In-text citation '{key}' has no matching reference entry in bibliography.",
                    severity="critical"
                ))
                
        logger.info(f"CitationVerifier: Checked in-text citations. Found {len(issues)} discrepancy issues.")
        return issues
