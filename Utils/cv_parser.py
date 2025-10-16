import fitz  # PyMuPDF
import re
import mammoth #docx
import os

def extract_text_docx(file_path):
    """Extract plain text from a .docx file using mammoth."""
    with open(file_path, "rb") as docx_file:
        result = mammoth.extract_raw_text(docx_file)
        return result.value
    
    
def extract_text_pymupdf(pdf_path):
    """
    Extract text using PyMuPDF (preserves layout and formatting better).
    """
    doc = fitz.open(pdf_path)
    text = "\n".join([page.get_text("text") for page in doc])
    return text.strip()

def remove_page_numbers(text):
    """
    Detect and remove page numbers from the text.
    Page numbers should be treated as standalone and removed.
    """
    # Regex to detect "Page <number>" or "Page <number> of <number>", case-insensitive
    page_number_pattern = re.compile(r'(^|\s)(Page|page)\s+\d+(\s+of\s+\d+)?($|\s)')

    # Split the text into lines and check for page numbers
    lines = text.split("\n")
    cleaned_lines = []

    for line in lines:
        if not page_number_pattern.search(line.strip()):
            # Only add lines that do not match the page number pattern
            cleaned_lines.append(line.strip())

    return "\n".join(cleaned_lines)

def extract_text_based_on_extension(file_path):
    """Detects the file extension and extracts text using the appropriate method."""
    # Check if the file exists
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"The file {file_path} does not exist.")
    
    # Get the file extension and convert to lowercase
    extension = os.path.splitext(file_path)[1].lower()
    
    # Extract text based on the extension
    if extension == ".docx":
        return extract_text_docx(file_path)
    elif extension == ".pdf":
        return extract_text_pymupdf(file_path)
    else:
        raise ValueError(f"Unsupported file extension: {extension}")
    
def split_text_into_lines(text):
    """
    Splits the extracted text into a list of lines.
    """
    lines = text.split("\n")  # Split by new lines
    return [line.strip() for line in lines if line.strip()]  # Remove empty lines & strip spaces

import re

# Dictionary to store section-specific keywords
SECTION_KEYWORDS = {
    "objective": [
        "career goal", "objective", "career objective", "employment objective", "professional objective",
        "career summary", "professional summary", "summary of qualifications", "summary","knowledge"
    ],
    "work_experience": [
        "career profile", "employment history", "work history", "work experience", "experience",
        "professional experience", "professional background", "additional experience", "career related experience", "related experience",
        "programming experience", "freelance", "freelance experience", "army experience", "military experience", "military background"
    ],
    "education": [
        "academic background", "academic experience", "programs", "courses", "related courses", "education", "qualifications",
        "educational background", "educational qualifications", "educational training", "education and training", "training",
        "academic training", "professional training", "course project experience", "related course projects", "internship experience",
        "internships", "apprenticeships", "college activities", "certifications", "special training"
    ],
    "skills": [
        "credentials", "areas of experience", "areas of expertise", "areas of knowledge", "skills", "other skills", "other abilities",
        "career related skills", "professional skills", "specialized skills", "technical skills", "computer skills", "personal skills",
        "computer knowledge", "technologies", "technical experience", "proficiencies", "languages", "language competencies and skills",
        "programming languages", "competencies"
    ],
    "misc": [
        "activities and honors", "activities", "affiliations", "professional affiliations", "associations", "professional associations",
        "memberships", "professional memberships", "athletic involvement", "community involvement", "referee", "civic activities",
        "extra-curricular activities", "professional activities", "volunteer work", "volunteer experience", "additional information",
        "interests","hobbies"
    ],
    "accomplishments": [
        "achievement", "licenses", "presentations", "conference presentations", "conventions", "dissertations", "exhibits", "papers",
        "publications", "professional publications", "research", "research grants","projects", "project", "research projects", "personal projects",
        "current research interests", "thesis", "theses"
    ],
    "languages":[ 
        "languages","language"
    ]
}

def find_section_start(lines, section):
    """
    Find the index where the section starts based on predefined keywords.
    """
    # Get the keywords for the section
    section_keywords = SECTION_KEYWORDS.get(section.lower())
    if not section_keywords:
        return None  # Return None if no keywords are found for the section

    for i, line in enumerate(lines):
        stripped_line = line.strip().lower()  # Normalize case
        
        # Check if line matches any keyword and has at most 3 words
        if any(re.search(keyword, stripped_line) for keyword in section_keywords) and len(stripped_line.split()) <= 3:
            return i  # Return index of the section start

    return None  # Return None if no section is found

def extract_section(lines, section):
    """
    Extracts the specified section from the resume based on predefined keywords.
    """
    section_start_index = find_section_start(lines, section)
    if section_start_index is None:
        return None  # No section found

    # Dynamically generate the stop keywords list, excluding the current section's keywords
    stop_keywords = []
    for sec, keywords in SECTION_KEYWORDS.items():
        if sec != section.lower():  # Exclude the current section's keywords
            stop_keywords.extend(keywords)
    
    stop_keywords = [r"\b" + re.escape(keyword) + r"\b" for keyword in stop_keywords]  # Create regex for stop keywords

    section_content = []
    
    for i in range(section_start_index + 1, len(lines)):  # Start from the next line
        stripped_line = lines[i].strip().lower()

        # Check if the line is a new section title (≤ 3 words)
        if any(re.search(keyword, stripped_line) for keyword in stop_keywords) and len(stripped_line.split()) <= 3:
            break  # Stop collecting if a new section starts

        section_content.append(lines[i])  # Add line to section content

    return "\n".join(section_content).strip()  # Return cleaned section content

def main():
    
    file_path = r"D:\PROJET_METIER\CV_parser_claidia\data\resume11.pdf"
    
    
    extracted_text = extract_text_based_on_extension(file_path)
    text=remove_page_numbers(extracted_text)
    lines = split_text_into_lines(text)  # Reuse previous function     
    
    # User input for the section they want to extract
    section_to_extract = "work_experience"  # Change this to any section like "education", "skills", etc.

    # Extract the specified section
    extracted_section = extract_section(lines, section_to_extract)
    
    if extracted_section:
        print(f"Extracted {section_to_extract.replace('_', ' ').title()} Section:\n")
        print(extracted_section)
    else:
        print(f"Could not find the {section_to_extract.replace('_', ' ').title()} section.")

if __name__ == "__main__":
    main()

   



