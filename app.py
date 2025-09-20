import streamlit as st
import fitz  # PyMuPDF for PDF reading
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re

st.set_page_config(page_title="Resume Checker", page_icon="📝")

def extract_text_from_pdf(pdf_file):
    """Extract text from uploaded PDF file"""
    try:
        pdf_bytes = pdf_file.read()
        pdf_document = fitz.open(stream=pdf_bytes, filetype="pdf")
        
        text = ""
        for page in pdf_document:
            text += page.get_text()
        
        pdf_document.close()
        return text.strip()
    except Exception as e:
        st.error(f"Error reading PDF: {str(e)}")
        return ""

def extract_skills(text):
    """Extract skills from text using keyword matching"""
    text_lower = text.lower()
    
    # Common technical skills to look for
    skills_dict = {
        'Programming': ['python', 'java', 'javascript', 'sql', 'r', 'c++', 'php', 'html', 'css'],
        'Data Tools': ['pandas', 'numpy', 'matplotlib', 'seaborn', 'tableau', 'power bi', 'excel', 'spark', 'hadoop'],
        'Databases': ['mysql', 'postgresql', 'mongodb', 'sqlite', 'oracle', 'redis'],
        'Cloud': ['aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins'],
        'Machine Learning': ['machine learning', 'deep learning', 'tensorflow', 'pytorch', 'scikit-learn', 'nlp', 'computer vision'],
        'Soft Skills': ['communication', 'leadership', 'teamwork', 'problem solving', 'analytical', 'project management']
    }
    
    found_skills = {}
    for category, skill_list in skills_dict.items():
        found_skills[category] = []
        for skill in skill_list:
            if skill in text_lower:
                found_skills[category].append(skill.title())
    
    return found_skills

def calculate_similarity_score(resume_text, jd_text):
    """Calculate similarity between resume and job description"""
    try:
        vectorizer = TfidfVectorizer(stop_words='english', ngram_range=(1, 2))
        tfidf_matrix = vectorizer.fit_transform([resume_text, jd_text])
        similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
        score = similarity * 100
        return round(score, 1)
    except:
        return 0

def get_verdict(score):
    """Get verdict based on score"""
    if score >= 75:
        return "High Match", "🟢"
    elif score >= 50:
        return "Medium Match", "🟡"
    else:
        return "Low Match", "🔴"

def find_missing_skills(resume_skills, jd_skills):
    """Find skills present in JD but missing from resume"""
    missing = {}
    for category in jd_skills:
        missing_in_category = []
        for skill in jd_skills[category]:
            if skill not in resume_skills.get(category, []):
                missing_in_category.append(skill)
        if missing_in_category:
            missing[category] = missing_in_category
    return missing

st.title("🎯 Resume Relevance Checker")
st.write("Upload resume and job description to get AI-powered relevance score with skill analysis")

# Create two columns for uploads
col1, col2 = st.columns(2)

with col1:
    st.subheader("📄 Upload Resume")
    resume_file = st.file_uploader("Choose resume file", type=['pdf'])
    
    if resume_file:
        st.success(f"✅ Resume uploaded: {resume_file.name}")

with col2:
    st.subheader("📋 Upload Job Description") 
    jd_file = st.file_uploader("Choose job description file", type=['pdf'])
    
    if jd_file:
        st.success(f"✅ JD uploaded: {jd_file.name}")

# Analysis button
if st.button("🔍 Analyze Resume", type="primary"):
    if resume_file and jd_file:
        with st.spinner("🤖 Analyzing resume content..."):
            # Extract text from both PDFs
            resume_text = extract_text_from_pdf(resume_file)
            jd_text = extract_text_from_pdf(jd_file)
            
            if resume_text and jd_text:
                # Calculate similarity score
                score = calculate_similarity_score(resume_text, jd_text)
                verdict, icon = get_verdict(score)
                
                # Extract skills from both documents
                resume_skills = extract_skills(resume_text)
                jd_skills = extract_skills(jd_text)
                
                # Find missing skills
                missing_skills = find_missing_skills(resume_skills, jd_skills)
                
                # Display results
                st.success("🚀 Analysis Complete!")
                
                # Show score with better formatting
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Relevance Score", f"{score}%")
                with col2:
                    st.metric("Match Level", verdict)
                with col3:
                    st.write(f"## {icon}")
                
                # Skills Analysis Section
                st.subheader("🛠️ Skills Analysis")
                
                # Two columns for skills comparison
                skill_col1, skill_col2 = st.columns(2)
                
                with skill_col1:
                    st.write("**✅ Skills Found in Resume:**")
                    for category, skills in resume_skills.items():
                        if skills:
                            st.write(f"**{category}:** {', '.join(skills)}")
                
                with skill_col2:
                    st.write("**❌ Missing Skills (Found in JD):**")
                    if missing_skills:
                        for category, skills in missing_skills.items():
                            if skills:
                                st.write(f"**{category}:** {', '.join(skills)}")
                    else:
                        st.write("Great! No obvious missing skills detected.")
                
                # Show preview of extracted text
                with st.expander("👀 Preview Extracted Content"):
                    st.write("**Resume Text (preview):**")
                    st.text(resume_text[:200] + "..." if len(resume_text) > 200 else resume_text)
                    st.write("**Job Description (preview):**")
                    st.text(jd_text[:200] + "..." if len(jd_text) > 200 else jd_text)
                    
            else:
                st.error("Could not extract text from one or both files. Please check your PDFs.")
    else:
        st.warning("Please upload both resume and job description files")

st.write("---")
st.write("**Team Members:** Add your names here")
st.write("**Hackathon Project:** Automated Resume Relevance Check System")
