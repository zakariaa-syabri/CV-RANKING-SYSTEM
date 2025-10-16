import mammoth

def extract_text_from_docx(file_path):
    """Extract plain text from a .docx file using mammoth."""
    if file_path.endswith('.docx'):
        with open(file_path, "rb") as docx_file:
            result = mammoth.extract_raw_text(docx_file)
            return result.value  # Returns the raw text as a string
    return ""  # Return empty string for non-.docx files

def main():
    docx_path = "resume11.docx"  # Change this to your DOCX file path
    text = extract_text_from_docx(docx_path)
    print(text)

if __name__ == "__main__":
    main()