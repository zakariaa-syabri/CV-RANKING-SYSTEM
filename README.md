# Semantic CV Ranking System

This project is an intelligent system designed to automate the process of screening and ranking Curriculum Vitae (CVs) based on their relevance to a given job description. It moves beyond simple keyword matching by employing a semantic understanding of the text, powered by modern NLP models. The system parses unstructured CVs (PDF and DOCX), compares them semantically to a job description, and provides a ranked list of the most suitable candidates.

This project was developed by **TABSISSI HOSSAM** and **SYABRI ZAKARIA** under the supervision of **M. HOSNI MOHAMED** at **ENSAM, Université Moulay Ismaïl**.

## ✨ Core Features

-   **Semantic Matching**: Uses Sentence-BERT embeddings to understand the context and meaning of text, not just keywords.
-   **Multi-Format Support**: Processes both `.pdf` and `.docx` CV files seamlessly.
-   **Intelligent CV Parsing**: Automatically identifies and extracts key sections from a CV, such as *Objective*, *Work Experience*, *Skills*, and *Education*.
-   **Experience-Weighted Ranking**: The ranking algorithm gives more weight to longer and more relevant work experiences by factoring in the duration of each role.
-   **Fine-Tuned for Recruitment**: The core Sentence-BERT model has been fine-tuned on a CV-specific dataset to better understand the nuances of recruitment language.
-   **Simple Web Interface**: A user-friendly Flask application allows recruiters to easily input a job description, upload multiple CVs, and get a ranked list in seconds.

## ⚙️ How It Works: System Architecture

The system follows a multi-stage pipeline to process and rank CVs:

1.  **Input**: The user provides a job description (broken down into an overview, tasks, and requirements) and uploads a batch of CV files via the Flask web interface.
2.  **CV Parsing (`cv_parser.py`)**:
    -   Text is extracted from each CV file using `PyMuPDF` for PDFs and `python-mammoth` for DOCX files.
    -   The raw text is cleaned and preprocessed to remove noise (e.g., page numbers).
    -   A rule-based parser uses a dictionary of keywords (`SECTION_KEYWORDS`) to segment the CV into a structured format (e.g., `{'objective': '...', 'work_experience': '...', 'skills': '...'}`).
    -   The work experience section is further processed to extract individual roles and calculate their duration in months.
3.  **Semantic Embedding (`ranking.py`)**:
    -   Both the sections of the parsed CV and the job description are fed into a fine-tuned `Sentence-BERT` model (`paraphrase-MiniLM-L6-v2`).
    -   The model converts these text chunks into high-dimensional numerical vectors (embeddings) that capture their semantic meaning.
4.  **Similarity Scoring & Ranking (`ranking.py`)**:
    -   **Cosine Similarity** is used to measure the relevance between corresponding sections of the CV and the job description. The final score is a composite of three key comparisons:
        -   CV Objective vs. Job Overview
        -   CV Work Experience vs. Job Tasks (weighted by duration)
        -   CV Skills/Education vs. Job Requirements
    -   The final similarity score for each CV is calculated as the mean of these individual scores.
5.  **Output (`app.py`)**: The system presents a ranked list of CVs, ordered from the highest to the lowest similarity score, allowing the recruiter to focus on the most promising candidates first.

## 📁 Project Structure

```
cv_ranking_system/                             
├── data/
│   ├── resume1.pdf            # Example resumes
│   └── ...
├── models/
│   └── fine_tuned_sbert/      # Fine-tuned Sentence-BERT model
├── templates/
│   └──matchresume.html 
├── utils/
│   ├── csvfile.py
│   ├── cv_parser.py
│   ├── DOCXectractor.py
│   ├── PDFextract.py
│   ├── ranking.py
│   ├── rejoin_split_words.py
│   └── split_exp_dur.py
├── app.py                     # Flask app to upload CVs and job description
├──README.md
└── requirements.txt           # Python dependencies
```

## 🚀 Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/cv-ranking-system.git
    cd cv-ranking-system
    ```

2.  **Create and activate a virtual environment (recommended):**
    ```bash
    python -m venv venv
    # On Windows
    venv\Scripts\activate
    # On macOS/Linux
    source venv/bin/activate
    ```

3.  **Install the required dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Place the fine-tuned model** (if provided separately) into the `models/fine_tuned_sbert/` directory.

## 🛠️ Usage

1.  **Run the Flask application:**
    ```bash
    python app.py
    ```

2.  **Open your web browser** and navigate to `http://127.0.0.1:5000`.

3.  **Fill in the job description fields** on the web page.

4.  **Upload one or more CVs** in PDF or DOCX format.

5.  **Click the "Rank Resumes" button** to see the ranked results.

## 🚧 Limitations and Future Work

As identified in the project report, there are several areas for future improvement:

-   **Improve Parsing Robustness**: The current heuristic-based parser is effective but can be fragile with non-standard CV layouts. This could be replaced with:
    -   A custom **Named Entity Recognition (NER)** model trained to identify sections and entities (like company names, dates, skills).
    -   **Large Language Models (LLMs)** like GPT or Llama for robust, zero-shot information extraction into a structured JSON format.
-   **Enhance Ranking Model**:
    -   Allow recruiters to **customize the weights** of different sections (e.g., give more importance to skills than education).
    -   Incorporate a **recency factor**, giving more weight to recent job experiences.
    -   Experiment with more powerful, specialized models like `DeBERTa-v3` for even finer semantic understanding.

## 👥 Authors

- **Hossam Tabsissi**  
- **Zakaria Syabri**  
- *Supervisor:* M. Hosni Mohamed

## 📅 Academic Year

**2024/2025** – ENSAM (École Nationale Supérieure des Arts et Métiers)