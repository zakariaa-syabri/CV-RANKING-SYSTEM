from flask import Flask, request, render_template
import os
from src.cv_parser import extract_text_based_on_extension, remove_page_numbers, split_text_into_lines, extract_section
from src.split_exp_dur import process_experiences
from src.ranking import encode_text, compute_overall_similarity

app = Flask(__name__)
UPLOAD_FOLDER = 'Uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def page():
    return render_template('matchresume.html')

@app.route("/matcher", methods=["GET", "POST"])
def matchresume():
    if request.method == "POST":
        # Get job description
        job_description = {
            "overview": request.form.get("job_overview", ""),
            "tasks": request.form.get("candidate_tasks", ""),
            "requirements": request.form.get("skills_qualifications", "")
        }
        
        # Get uploaded resumes
        resumes = request.files.getlist("resumes")
        
        # Initialize extracted_data
        extracted_data = []
        
        # Only process if resumes are uploaded
        if resumes and any(resume.filename for resume in resumes):
            sections_to_extract = ["objective", "work_experience", "accomplishments", "education", "skills"]
            
            for resume in resumes:
                if not resume.filename:
                    continue
                file_path = os.path.join(UPLOAD_FOLDER, resume.filename)
                resume.save(file_path)
                
                # Extract and clean text
                extracted_text = extract_text_based_on_extension(file_path)
                text = remove_page_numbers(extracted_text)
                lines = split_text_into_lines(text)
                
                # Extract sections
                resume_data = {}
                for section in sections_to_extract:
                    extracted_section = extract_section(lines, section)
                    resume_data[section] = extracted_section if extracted_section else ""
                resume_data["filename"] = resume.filename
                
                # Process work_experience into experiences
                work_experience_text = resume_data["work_experience"]
                if work_experience_text:
                    experiences = process_experiences(work_experience_text)
                else:
                    experiences = []
                resume_data["experiences"] = experiences
                
                extracted_data.append(resume_data)
                os.remove(file_path)
            
            # Rank CVs
            if extracted_data:
                job_overview_vec = encode_text(job_description["overview"])
                job_tasks_vec = encode_text(job_description["tasks"])
                job_requirements_vec = encode_text(job_description["requirements"])
                
                for resume_data in extracted_data:
                    score = compute_overall_similarity(
                        resume_data,
                        job_overview_vec,
                        job_tasks_vec,
                        job_requirements_vec
                    )
                    resume_data["similarity_score"] = score
                
                # Sort by similarity_score
                extracted_data.sort(key=lambda x: x["similarity_score"], reverse=True)
                
                # Prepare ranked_cvs
                ranked_cvs = [(d["filename"], d["similarity_score"]) for d in extracted_data]
                
                return render_template('matchresume.html', ranked_cvs=enumerate(ranked_cvs, start=1))
        
        return render_template('matchresume.html', ranked_cvs=None)
    
    return render_template('matchresume.html', ranked_cvs=None)

if __name__ == "__main__":
    app.run(debug=True)