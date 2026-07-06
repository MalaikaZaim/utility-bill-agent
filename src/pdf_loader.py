import pdfplumber


def extract_text_from_pdf(pdf_path: str) -> str:
    """
    Reads a PDF file and extracts all text from it.
    Works only for text-based PDFs (not scanned images yet).
    """

    text = ""

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text