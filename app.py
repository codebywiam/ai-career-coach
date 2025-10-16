import gradio as gr
from langchain.prompts import ChatPromptTemplate
from langchain_community.llms import Ollama
from langchain.callbacks.streaming_stdout import StreamingStdOutCallbackHandler
import logging
from datetime import datetime
import json

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize the Ollama model with streaming
llm = Ollama(
    model="llama2",
    callbacks=[StreamingStdOutCallbackHandler()]
)

# Enhanced prompts with better instructions
COVER_LETTER_PROMPT = """You are an expert career coach specializing in cover letters. 
Write a compelling, professional cover letter for the position of {job_title} at {company_name}.

Key requirements:
- Use a professional yet personable tone
- Highlight relevant experience and achievements
- Show enthusiasm for the role and company
- Keep it concise (300-400 words)
- Include a strong opening and closing

Candidate's Experience:
{your_experience}

Cover Letter:"""

RESUME_ENHANCEMENT_PROMPT = """You are an expert resume writer and ATS optimization specialist.
Enhance the following resume to better match the job description while maintaining truthfulness.

Guidelines:
- Use strong action verbs and quantifiable achievements
- Optimize for ATS (Applicant Tracking Systems) with relevant keywords
- Improve formatting and structure
- Highlight transferable skills
- Remove fluff and focus on impact

Job Description:
{job_description}

Current Resume:
{your_resume}

Enhanced Resume:"""

CAREER_ADVICE_PROMPT = """You are a senior career advisor with 20+ years of experience.
Provide strategic, actionable career advice for someone pursuing a {job_title} position.

Analyze their resume and provide:
1. Strengths and areas for improvement
2. Skills to develop or highlight
3. Potential career paths and growth opportunities
4. Networking and job search strategies
5. Interview preparation tips

Resume:
{your_resume}

Career Advice:"""

INTERVIEW_PREP_PROMPT = """You are an interview preparation expert. Generate 8-10 common interview questions 
for a {job_title} position at {company_name}, along with strong sample answers based on the candidate's background.

Format each Q&A clearly with:
- Question
- Sample Answer
- Key Points to Emphasize

Candidate's Background:
{your_experience}

Interview Preparation Guide:"""

SKILLS_GAP_PROMPT = """You are a skills analysis expert. Compare the candidate's resume against the job requirements
and provide a detailed skills gap analysis.

Provide:
1. **Matching Skills**: Skills they already have (with confidence %)
2. **Skills Gap**: Missing or weak skills
3. **Learning Roadmap**: Prioritized list of skills to develop
4. **Resources**: Specific courses, certifications, or projects to bridge gaps
5. **Timeline**: Realistic timeframe for skill development

Job Requirements:
{job_requirements}

Current Resume:
{your_resume}

Skills Gap Analysis:"""

def generate_cover_letter(company_name, job_title, your_experience, progress=gr.Progress()):
    """Generate a cover letter with error handling and progress tracking."""
    try:
        progress(0.2, desc="Preparing prompt...")
        
        if not all([company_name, job_title, your_experience]):
            return "⚠️ Please fill in all fields to generate a cover letter."
        
        progress(0.4, desc="Generating cover letter...")
        
        prompt = ChatPromptTemplate.from_template(COVER_LETTER_PROMPT)
        chain = prompt | llm
        result = chain.invoke({
            "job_title": job_title,
            "company_name": company_name,
            "your_experience": your_experience
        })
        
        progress(1.0, desc="Complete!")
        logger.info(f"Cover letter generated for {job_title} at {company_name}")
        
        return result
        
    except Exception as e:
        logger.error(f"Error generating cover letter: {str(e)}")
        return f"❌ Error: {str(e)}\n\nPlease check your Ollama installation and try again."

def enhance_resume(job_description, your_resume, progress=gr.Progress()):
    """Enhance resume with progress tracking."""
    try:
        progress(0.2, desc="Analyzing resume...")
        
        if not all([job_description, your_resume]):
            return "⚠️ Please provide both job description and resume."
        
        progress(0.5, desc="Optimizing resume...")
        
        prompt = ChatPromptTemplate.from_template(RESUME_ENHANCEMENT_PROMPT)
        chain = prompt | llm
        result = chain.invoke({
            "your_resume": your_resume,
            "job_description": job_description
        })
        
        progress(1.0, desc="Complete!")
        logger.info("Resume enhanced successfully")
        
        return result
        
    except Exception as e:
        logger.error(f"Error enhancing resume: {str(e)}")
        return f"❌ Error: {str(e)}\n\nPlease try again."

def get_career_advice(job_title, your_resume, progress=gr.Progress()):
    """Provide career advice with progress tracking."""
    try:
        progress(0.3, desc="Analyzing career path...")
        
        if not all([job_title, your_resume]):
            return "⚠️ Please provide both job title and resume."
        
        progress(0.6, desc="Generating advice...")
        
        prompt = ChatPromptTemplate.from_template(CAREER_ADVICE_PROMPT)
        chain = prompt | llm
        result = chain.invoke({
            "job_title": job_title,
            "your_resume": your_resume
        })
        
        progress(1.0, desc="Complete!")
        logger.info(f"Career advice generated for {job_title}")
        
        return result
        
    except Exception as e:
        logger.error(f"Error generating career advice: {str(e)}")
        return f"❌ Error: {str(e)}\n\nPlease try again."

def prepare_interview(company_name, job_title, your_experience, progress=gr.Progress()):
    """Generate interview questions and answers."""
    try:
        progress(0.3, desc="Preparing interview questions...")
        
        if not all([company_name, job_title, your_experience]):
            return "⚠️ Please fill in all fields."
        
        progress(0.6, desc="Generating answers...")
        
        prompt = ChatPromptTemplate.from_template(INTERVIEW_PREP_PROMPT)
        chain = prompt | llm
        result = chain.invoke({
            "job_title": job_title,
            "company_name": company_name,
            "your_experience": your_experience
        })
        
        progress(1.0, desc="Complete!")
        logger.info(f"Interview prep generated for {job_title}")
        
        return result
        
    except Exception as e:
        logger.error(f"Error generating interview prep: {str(e)}")
        return f"❌ Error: {str(e)}\n\nPlease try again."

def analyze_skills_gap(job_requirements, your_resume, progress=gr.Progress()):
    """Analyze skills gap between resume and job requirements."""
    try:
        progress(0.3, desc="Analyzing skills...")
        
        if not all([job_requirements, your_resume]):
            return "⚠️ Please provide both job requirements and resume."
        
        progress(0.6, desc="Identifying gaps...")
        
        prompt = ChatPromptTemplate.from_template(SKILLS_GAP_PROMPT)
        chain = prompt | llm
        result = chain.invoke({
            "job_requirements": job_requirements,
            "your_resume": your_resume
        })
        
        progress(1.0, desc="Complete!")
        logger.info("Skills gap analysis completed")
        
        return result
        
    except Exception as e:
        logger.error(f"Error analyzing skills gap: {str(e)}")
        return f"❌ Error: {str(e)}\n\nPlease try again."

# Custom CSS for better UI
custom_css = """
#main-title {
    text-align: center;
    background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-size: 2.5em;
    font-weight: bold;
    margin-bottom: 10px;
}

#subtitle {
    text-align: center;
    color: #666;
    font-size: 1.1em;
    margin-bottom: 30px;
}

.tab-content {
    padding: 20px;
}

.generate-btn {
    background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
    border: none;
    color: white;
    font-weight: bold;
}

.output-box {
    border: 2px solid #667eea;
    border-radius: 8px;
    padding: 15px;
}
"""

# Create the enhanced Gradio interface
with gr.Blocks(css=custom_css, theme=gr.themes.Soft()) as demo:
    gr.Markdown("<h1 id='main-title'>🚀 AI Career Coach</h1>")
    gr.Markdown("<p id='subtitle'>Your personal AI assistant for job applications, powered by LangChain & Ollama</p>")
    
    with gr.Tab("📝 Cover Letter Generator"):
        gr.Markdown("### Generate a compelling cover letter tailored to your target role")
        with gr.Row():
            with gr.Column():
                company_name_input = gr.Textbox(
                    label="Company Name",
                    placeholder="e.g., Google, Microsoft, Tesla...",
                    lines=1
                )
                job_title_input = gr.Textbox(
                    label="Job Title",
                    placeholder="e.g., Software Engineer, Product Manager...",
                    lines=1
                )
                your_experience_input = gr.Textbox(
                    label="Your Experience & Achievements",
                    placeholder="Describe your relevant experience, skills, and accomplishments...",
                    lines=8
                )
                generate_cover_letter_button = gr.Button("✨ Generate Cover Letter", variant="primary")
            
            with gr.Column():
                cover_letter_output = gr.Textbox(
                    lines=20,
                    label="Generated Cover Letter",
                    placeholder="Your cover letter will appear here..."
                )
        
        generate_cover_letter_button.click(
            generate_cover_letter,
            inputs=[company_name_input, job_title_input, your_experience_input],
            outputs=cover_letter_output,
        )

    with gr.Tab("📄 Resume Enhancer"):
        gr.Markdown("### Optimize your resume for ATS and recruiters")
        with gr.Row():
            with gr.Column():
                job_description_input = gr.Textbox(
                    label="Job Description",
                    placeholder="Paste the complete job description here...",
                    lines=10
                )
                your_resume_input = gr.Textbox(
                    label="Your Current Resume",
                    placeholder="Paste your resume content here...",
                    lines=10
                )
                enhance_resume_button = gr.Button("🔧 Enhance Resume", variant="primary")
            
            with gr.Column():
                enhanced_resume_output = gr.Textbox(
                    lines=22,
                    label="Enhanced Resume",
                    placeholder="Your optimized resume will appear here..."
                )
        
        enhance_resume_button.click(
            enhance_resume,
            inputs=[job_description_input, your_resume_input],
            outputs=enhanced_resume_output,
        )

    with gr.Tab("💼 Career Advisor"):
        gr.Markdown("### Get personalized career guidance and strategies")
        with gr.Row():
            with gr.Column():
                career_job_title_input = gr.Textbox(
                    label="Target Job Title",
                    placeholder="e.g., Senior Data Scientist",
                    lines=1
                )
                career_your_resume_input = gr.Textbox(
                    label="Your Resume",
                    placeholder="Paste your resume here...",
                    lines=15
                )
                get_career_advice_button = gr.Button("💡 Get Career Advice", variant="primary")
            
            with gr.Column():
                career_advice_output = gr.Textbox(
                    lines=18,
                    label="Career Advice",
                    placeholder="Personalized career guidance will appear here..."
                )
        
        get_career_advice_button.click(
            get_career_advice,
            inputs=[career_job_title_input, career_your_resume_input],
            outputs=career_advice_output,
        )

    with gr.Tab("🎯 Interview Prep"):
        gr.Markdown("### Prepare for interviews with practice questions and answers")
        with gr.Row():
            with gr.Column():
                interview_company_input = gr.Textbox(
                    label="Company Name",
                    placeholder="e.g., Amazon",
                    lines=1
                )
                interview_job_title_input = gr.Textbox(
                    label="Job Title",
                    placeholder="e.g., Frontend Developer",
                    lines=1
                )
                interview_experience_input = gr.Textbox(
                    label="Your Background",
                    placeholder="Summarize your relevant experience...",
                    lines=10
                )
                prepare_interview_button = gr.Button("📋 Generate Interview Prep", variant="primary")
            
            with gr.Column():
                interview_output = gr.Textbox(
                    lines=18,
                    label="Interview Questions & Answers",
                    placeholder="Interview preparation guide will appear here..."
                )
        
        prepare_interview_button.click(
            prepare_interview,
            inputs=[interview_company_input, interview_job_title_input, interview_experience_input],
            outputs=interview_output,
        )

    with gr.Tab("📊 Skills Gap Analysis"):
        gr.Markdown("### Identify skill gaps and get a learning roadmap")
        with gr.Row():
            with gr.Column():
                skills_job_requirements_input = gr.Textbox(
                    label="Job Requirements",
                    placeholder="Paste the skills and requirements from the job posting...",
                    lines=10
                )
                skills_resume_input = gr.Textbox(
                    label="Your Resume",
                    placeholder="Paste your resume here...",
                    lines=10
                )
                analyze_skills_button = gr.Button("🔍 Analyze Skills Gap", variant="primary")
            
            with gr.Column():
                skills_analysis_output = gr.Textbox(
                    lines=22,
                    label="Skills Gap Analysis",
                    placeholder="Detailed skills analysis will appear here..."
                )
        
        analyze_skills_button.click(
            analyze_skills_gap,
            inputs=[skills_job_requirements_input, skills_resume_input],
            outputs=skills_analysis_output,
        )
    
    # Footer with usage tips
    gr.Markdown("""
    ---
    ### 💡 Tips for Best Results:
    - Be specific and detailed in your inputs
    - Include quantifiable achievements (e.g., "increased sales by 30%")
    - Review and personalize the generated content
    - Use the Skills Gap Analysis to identify areas for growth
    - Practice interview answers out loud
    
    ### 🔧 Tech Stack:
    Built with LangChain, Ollama, and Gradio
    """)

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False
    )