import streamlit as st
from pdfextractor import text_extractor
from langchain_google_genai import ChatGoogleGenerativeAI
import os 

# First Lest configure the model
gemini_api_key = os.getenv('Google_API_KEY1')

model = ChatGoogleGenerativeAI(
    model = 'gemini-2.5-flash-lite',
    api_key = gemini_api_key,
    temperature=0.9 
)


# Lets create a side bar to upload the resume
st.sidebar.title('Upload Your Resume (Only PDF)')
file = st.sidebar.file_uploader('Resume',type=['pdf'])

if file:
    file_text = text_extractor(file)
    st.sidebar.success('File Uploaded Successfully')

# Create the main of the application
st.title(':orange[SKILLMATCH:-] :blue[AI Assisted Skill Matching Tool]',width='content')
st.markdown('#### :green[This Application will match and analyze Your Resume and the Job Description]',width='content')
tips='''
Follow these Steps:
1. Upload your resume(PDF Only) in side bar 
2. Copy and Paste the Job Description Below.
3. Click on submit and the run the application
'''
st.write(tips)

job_desc = st.text_area(':red[Copy and Paste your job Description over here]',max_chars=50000)

if st.button('SUBMIT'):
    with st.spinner('Processing......'):
        prompt = f'''
        <Role> You are an expert in analyzing resume and matching it with the job description.
        <Goal> Match the resume and the job description provided by the applicant and create a report.

        <Context> The following content has been provided by the applicant:
        * Resume : {file_text}
        * Job Description : {job_desc}

        <Format> The report should follow these steps:
        * Give a brief description of applicant in 3 to 5 lines.
        * Describe in percentage what are the chance of this resume of getting selected.
        * Need not be exact percentage , you can give interval of percentage.
        * Give the Expected ATS Score along with matching and non matching keywords
        * Perform SWOT Analysis and explain each parameter ie Strength ,Weakness, Opportunity and Threat.
        * Give what all section in current resume that are require to be changed in order improve ATS Score and Selection Percentage.
        * Show both current version and improved version of the section in resume.
        * Create two Sample resume which can maximise the ATS Score and selection Percentage

        <Instruction>
        * Use Bullet Points For explantion wherever possible
        * Create Tables for description where ever required
        * Strictly do not add any new skill in sample resume
        * The Format of sample resumes should be in such a way that they can be copied and pasted in directly in Word.
        '''
        response = model.invoke(prompt)
        st.write(response.content)