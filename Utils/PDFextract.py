import fitz  # PyMuPDF
from pdfminer.high_level import extract_text
import re


def extract_text_pymupdf(pdf_path):
    """
    Extract text using PyMuPDF (preserves layout and formatting better).
    """
    doc = fitz.open(pdf_path)
    text = "\n".join([page.get_text("text") for page in doc])
    print("Extracted Text (PyMuPDF):\n", text)  # Debugging output
    return text.strip()

def remove_page_numbers(text):
    """
    Detect and separate page numbers from the text. Page numbers should be treated as standalone.
    """
    # Regex to detect "Page <number>" or "Page <number> of <number>", case-insensitive
    page_number_pattern = re.compile(r'(^|\s)(Page|page)\s+\d+(\s+of\s+\d+)?($|\s)')

    # Split the text into lines and check for page numbers
    lines = text.split("\n")
    cleaned_lines = []

    for line in lines:
        # If the line contains "Page" followed by a number, treat it as a page number
        if page_number_pattern.search(line.strip()):
            # If it detects a page number, add it as a standalone line
            cleaned_lines.append(f"[Page Number Detected: {line.strip()}]")
        else:
            # Otherwise, add the line normally to the content
            cleaned_lines.append(line.strip())

    return "\n".join(cleaned_lines)



# Example usage
if __name__ == "__main__":
    pdf_path = "resume11.pdf"
    
    # Extract text using PyMuPDF
    print("\nUsing PyMuPDF:\n")
    extracted_text_pymupdf = extract_text_pymupdf(pdf_path)
    
    # Remove page numbers from the extracted text and treat them as standalone
    cleaned_text = remove_page_numbers(extracted_text_pymupdf)
    
    # Print the cleaned text with page numbers separated
    print("\nCleaned Text (Page Numbers Detected Separately):\n", cleaned_text)
