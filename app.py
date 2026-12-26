import streamlit as st

# ==============================
# Project Links
# ==============================

CSV_APP_URL = "https://csv-automation-dashboard.streamlit.app/"
CSV_GITHUB_URL = "https://github.com/Devcods/csv"

AI_CHATBOT_APP_URL = "https://decodes-pdf-chatbot.streamlit.app/"
AI_CHATBOT_GITHUB_URL = "https://github.com/Devcods/project-ai-chatbot"

FIVERR_URL = "https://www.fiverr.com/developer238"
GITHUB_PROFILE_URL = "https://github.com/Devcods"
LINKEDIN_URL = "https://www.linkedin.com/in/mann-patel-ai"


# ==============================
# Page setup
# ==============================

st.set_page_config(
    page_title="Devcods Portfolio",
    page_icon="💻",
    layout="wide"
)


# ==============================
# Header
# ==============================

st.title("Devcods Portfolio")
st.subheader("Python Automation and AI Chatbot Developer")

st.write(
    "I build practical Python tools, automation dashboards, and AI chatbot apps "
    "that help users save time, clean data, and work with documents more easily."
)

col_a, col_b, col_c = st.columns(3)

with col_a:
    st.link_button("View GitHub", GITHUB_PROFILE_URL)

with col_b:
    st.link_button("View Fiverr", FIVERR_URL)

with col_c:
    st.link_button("View LinkedIn", LINKEDIN_URL)

st.divider()


# ==============================
# About section
# ==============================

st.header("About Me")

st.write(
    """
I am a Python developer focused on building useful tools with Streamlit, Pandas,
OpenAI, LangChain, Chroma, and automation libraries.

I enjoy creating simple and practical apps that solve real problems. My main focus
is building automation tools, data dashboards, and AI document chatbots.
"""
)

st.divider()


# ==============================
# Skills section
# ==============================

st.header("Skills")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("Python Automation")
    st.write(
        """
- CSV automation  
- Excel automation  
- Data cleaning  
- File processing  
- Business workflow tools  
"""
    )

with col2:
    st.subheader("AI Development")
    st.write(
        """
- OpenAI API  
- LangChain  
- Chroma vector search  
- PDF Q&A chatbot  
- Document-based AI apps  
"""
    )

with col3:
    st.subheader("Web Apps")
    st.write(
        """
- Streamlit dashboards  
- Clean user interface  
- Data visualization  
- GitHub deployment  
- Streamlit Cloud deployment  
"""
    )

st.divider()


# ==============================
# Projects section
# ==============================

st.header("Projects")

project1, project2 = st.columns(2)

with project1:
    st.subheader("CSV/Excel Automation Dashboard")

    st.write(
        """
This project is a Streamlit dashboard that helps users upload CSV or Excel files,
clean messy data, view summary statistics, create charts, and download the cleaned file.
"""
    )

    st.write("**Main Features:**")
    st.write(
        """
- Upload CSV and Excel files  
- Preview uploaded data  
- Remove duplicate rows  
- Fill missing numeric values  
- Fill missing text values  
- View dataset summary  
- Create bar and line charts  
- Download cleaned CSV file  
"""
    )

    st.write("**Tech Stack:**")
    st.write("Python, Streamlit, Pandas, Matplotlib, OpenPyXL")

    btn1, btn2 = st.columns(2)

    with btn1:
        st.link_button("Open Live App", CSV_APP_URL)

    with btn2:
        st.link_button("GitHub Repo", CSV_GITHUB_URL)


with project2:
    st.subheader("AI Document Q&A Chatbot")

    st.write(
        """
This project is an AI document chatbot where users can upload a PDF and ask
questions about the document. The app retrieves relevant text from the PDF and
uses an AI model to generate answers.
"""
    )

    st.write("**Main Features:**")
    st.write(
        """
- Upload PDF documents  
- Extract text from PDF files  
- Split document text into chunks  
- Create embeddings  
- Store and search vectors using Chroma  
- Retrieve relevant document sections  
- Generate document-based answers  
- Simple Streamlit interface  
"""
    )

    st.write("**Tech Stack:**")
    st.write("Python, Streamlit, OpenAI, LangChain, Chroma, PDF processing")

    btn3, btn4 = st.columns(2)

    with btn3:
        st.link_button("Open Live App", AI_CHATBOT_APP_URL)

    with btn4:
        st.link_button("GitHub Repo", AI_CHATBOT_GITHUB_URL)

st.divider()


# ==============================
# Services section
# ==============================

st.header("Services I Can Provide")

st.write(
    """
I can help with:

- Python automation scripts  
- CSV and Excel data cleaning tools  
- Streamlit dashboards  
- AI document Q&A chatbots  
- PDF chatbot apps  
- Small business automation tools  
- Python bug fixing  
- Data processing scripts  
"""
)

st.divider()


# ==============================
# Why work with me section
# ==============================

st.header("Why Work With Me?")

st.write(
    """
- I build simple and practical tools  
- I write clean Python code  
- I focus on real business use cases  
- I provide working demos and source code  
- I can explain the project clearly  
"""
)

st.divider()


# ==============================
# Contact section
# ==============================

st.header("Contact")

st.write(
    """
Have an idea for a Python automation tool or AI chatbot?

You can contact me through Fiverr, GitHub, or LinkedIn.
"""
)

contact1, contact2, contact3 = st.columns(3)

with contact1:
    st.link_button("Contact on Fiverr", FIVERR_URL)

with contact2:
    st.link_button("GitHub Profile", GITHUB_PROFILE_URL)

with contact3:
    st.link_button("LinkedIn Profile", LINKEDIN_URL)