"""
PDF Exporter service stub for Milestone 6 document generation.
"""
from typing import Optional


class PDFExporterService:
    """Stub service for generating tailored resume PDFs and application packages."""

    async def export_resume_pdf(self, resume_text: str, filename: Optional[str] = None) -> bytes:
        """Renders resume markdown or HTML to PDF bytes."""
        raise NotImplementedError("PDF Exporter Service stub — to be implemented in Milestone 6")
