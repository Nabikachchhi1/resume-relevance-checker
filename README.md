# 🎯 Automated Resume Relevance Check System

**AI-Powered Resume Screening for Modern Recruitment**

Built for Theme-2 Hackathon | September 2025

## 🚀 Problem Statement

At Innomatics Research Labs, resume evaluation is currently manual, inconsistent, and time-consuming. Every week, the placement team receives 18-20 job requirements with thousands of applications, leading to:
- Delays in shortlisting candidates
- Inconsistent judgments across evaluators  
- High workload reducing focus on interview prep and student guidance

## 💡 Solution

Our **Automated Resume Relevance Check System** uses AI and machine learning to:
- ✅ **Instantly analyze** resumes against job descriptions
- ✅ **Calculate relevance scores** (0-100%) with verdicts
- ✅ **Identify missing skills** and gaps
- ✅ **Extract skills automatically** from both documents
- ✅ **Provide actionable insights** for candidates

## 🛠️ Tech Stack

- **Frontend:** Streamlit (Web Interface)
- **Backend:** Python 3.12
- **PDF Processing:** PyMuPDF 
- **NLP/AI:** scikit-learn, TF-IDF Vectorization
- **Skills Analysis:** Regex Pattern Matching + Categorization
- **Deployment:** Streamlit Cloud Ready

## 🎯 Key Features

### 📊 Relevance Scoring
- **Semantic Analysis:** TF-IDF vectorization with cosine similarity
- **0-100% Score:** Clear relevance percentage
- **Verdict System:** High/Medium/Low match categories
- **Visual Indicators:** Color-coded results

### 🛠️ Skills Analysis  
- **Automatic Extraction:** Identifies technical and soft skills
- **Gap Detection:** Shows missing skills from job requirements
- **Categorized Display:** Programming, Data Tools, Cloud, ML, etc.
- **Side-by-side Comparison:** Found vs Missing skills

### 📄 Document Processing
- **PDF Support:** Robust text extraction from resumes and JDs
- **Preview Feature:** Shows extracted content for verification
- **Error Handling:** Graceful handling of corrupted files

## 🚀 Quick Start

### Prerequisites
Python 3.8+
pip package manager


### Installation
Clone repository
git clone https://github.com/Nabikachchhi1/resume-relevance-checker.git
cd resume-relevance-checker

Install dependencies
pip install streamlit PyMuPDF python-docx scikit-learn

Run application
streamlit run app.py


### Usage
1. 📤 **Upload Resume** (PDF format)
2. 📤 **Upload Job Description** (PDF format) 
3. 🔍 **Click "Analyze Resume"**
4. 📊 **View Results:**
   - Relevance Score & Verdict
   - Skills Analysis (Found vs Missing)
   - Content Preview

## 📈 Demo Results

**Test Case:** Data Analyst Resume vs Manufacturing JD
- **Score:** 15.2% (Low Match)
- **Found Skills:** Python, SQL, Pandas, Power BI
- **Missing Skills:** AWS, Excel, Machine Learning, NLP

## 🏗️ System Architecture
📤 File Upload (PDF)
↓
🔍 Text Extraction (PyMuPDF)
↓
🛠️ Skills Extraction (Pattern Matching)
↓
🤖 Similarity Analysis (TF-IDF + Cosine)
↓
📊 Score Calculation & Verdict
↓
🎯 Results Display (Streamlit)


## 🎬 Live Demo

**Try it yourself:**
1. Run locally: `streamlit run app.py`  
2. Upload sample PDFs
3. Get instant AI-powered analysis!

## 👥 Team

**Team Members:** [Add your names here]

## 📝 Future Enhancements

- 🤖 **LLM Integration:** GPT-powered improvement suggestions
- 🌐 **Multi-format Support:** DOCX, TXT files
- 📊 **Bulk Processing:** Analyze multiple resumes  
- 🔗 **ATS Integration:** Connect with existing HR systems
- 📈 **Analytics Dashboard:** Hiring trends and insights

## 📄 License

MIT License - Built for Educational/Hackathon Purpose

## 🙏 Acknowledgments

- Innomatics Research Labs for the problem statement
- Hackathon organizers for the opportunity
- Open source community for amazing tools

---

**Made with ❤️ for Theme-2 Hackathon | September 2025**
