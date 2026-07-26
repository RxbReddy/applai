import hashlib
from backend.utils.normalizer import normalize_company_name


def generate_job_fingerprint(company_name: str, job_title: str, location: str | None = None) -> str:
    """Generates an exact SHA256 fingerprint for a job listing."""
    company_clean = normalize_company_name(company_name)
    title_clean = job_title.strip().lower() if job_title else ""
    loc_clean = location.strip().lower() if location else ""
    
    raw = f"{company_clean}|{title_clean}|{loc_clean}"
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()
