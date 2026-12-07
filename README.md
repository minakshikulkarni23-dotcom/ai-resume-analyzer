# 📄 AI-Powered Resume Analyzer

An interactive web application built with Python and Streamlit that parses PDF resumes, categorizes candidate skills, matches profiles against target job descriptions, and generates downloadable evaluation reports.

## 🚀 Features

* **Automated PDF Parsing:** Extracts clean text from uploaded PDF resumes using `PyPDF2` and `BytesIO` stream handling.
* **Smart Skill Categorization:** Automatically identifies and groups technical and interpersonal competencies into **Programming**, **AI & Data Science**, and **Soft Skills**.
* **Job Description Matching:** Compares resume content against custom job descriptions using Regex keyword extraction to calculate a match score and highlight missing skills.
* **Visual Analytics:** Displays interactive bar charts breaking down skill distribution across categories using `Pandas` and Streamlit charts.
* **Section Verification:** Checks resumes for essential structural sections (Education, Experience, Projects, Skills) to ensure ATS readiness.
* **Downloadable Reports:** Generates a formatted plain-text summary report that users can download with one click.

## 🛠️ Tech Stack

* **Frontend & Framework:** Streamlit
* **Language:** Python 3.x
* **Data Handling & Analytics:** Pandas
* **PDF Processing:** PyPDF2, BytesIO
* **Text Processing:** Regular Expressions (`re`)

## 💻 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/minakshikulkarni23-dotcom/ai-resume-analyzer.git](https://github.com/minakshikulkarni23-dotcom/ai-resume-analyzer.git)
   cd ai-resume-analyzer