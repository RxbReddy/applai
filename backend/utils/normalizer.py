import re


def normalize_company_name(name: str) -> str:
    """Canonicalizes company names for deduplication and caching."""
    if not name:
        return ""
    
    clean = name.strip()
    # Remove trailing punctuation
    clean = re.sub(r"[,;]+", "", clean)
    
    # Remove common corporate suffixes (Inc, LLC, Corp, Ltd, Co, Technologies)
    suffixes = [
        r"\binc\b\.?", r"\bllc\b\.?", r"\bcorp\b\.?",
        r"\bcorporation\b", r"\bltd\b\.?", r"\blimited\b",
        r"\bco\b\.?", r"\bcompany\b", r"\btechnologies\b", r"\btech\b"
    ]
    pattern = re.compile(r"|".join(suffixes), re.IGNORECASE)
    clean = pattern.sub("", clean)
    clean = re.sub(r"\s+", " ", clean).strip().lower()
    return clean


def canonical_company_key(name: str, domain: str | None = None) -> str:
    """Returns canonical unique key for company research caching."""
    if domain:
        clean_domain = domain.lower().replace("http://", "").replace("https://", "").replace("www.", "").split("/")[0]
        if clean_domain:
            return f"domain:{clean_domain}"
    return f"name:{normalize_company_name(name)}"
