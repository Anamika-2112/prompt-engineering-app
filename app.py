import streamlit as st

st.set_page_config(page_title="AI Prompt Engineering App")
st.markdown("## 🚀 Prompt Engineering Internship Project")

st.sidebar.title("Navigation")
st.sidebar.write("AI Prompt Tools")

st.title("🤖 AI Prompt Engineering App")
st.write("Choose a prompt tool below")


option = st.selectbox(
    "Select Tool",
    [
        "Career Advisor",
        "Essay Writer",
        "Startup Idea Generator",
        "Resume Builder",
        "Lab Report Generator",
        "Code Assistant",
        "Cybersecurity Advisor",
        "Study Planner",
        "Interview Question Generator",
        "Email Writer"
    ]
)
user_input = st.text_area("Enter your topic or details")

if st.button("Generate"):

    if option == "Career Advisor":
        prompt = f"""
        Act as an AI Career Coach.
        Analyze the following skills and suggest:
        - Best career options
        - Skills to improve
        - Roadmap

        Details: {user_input}
        """

    elif option == "Essay Writer":
        prompt = f"""
        Write a detailed essay on:
        {user_input}
        Include introduction, body, and conclusion.
        """

    elif option == "Startup Idea Generator":
        prompt = f"""
        Generate startup ideas related to:
        {user_input}

        Include:
        - Problem
        - Solution
        - Target audience
        - Revenue model
        """

    elif option == "Resume Builder":
        prompt = f"""
        Create a professional ATS-friendly resume using:
        {user_input}
        """

    elif option == "Lab Report Generator":
        prompt = f"""
        Generate a lab report on:
        {user_input}

        Include:
        - Aim
        - Theory
        - Procedure
        - Result
        - Conclusion
        """
    elif option == "Code Assistant":
        prompt = f"""
        Act as an AI Coding Assistant.

         Help with:
        - Writing code
        - Debugging
        - Explaining logic
        - Improving performance

         Programming topic:
         {user_input}
         """
    elif option == "Cybersecurity Advisor":
        prompt = f"""
        Act as a Cybersecurity Expert.

        Explain:
        - Security risks
        - Prevention methods
        - Safe practices
        - Cyber attacks related to:

        {user_input}
          """
    elif option == "Study Planner":
        prompt = f"""
        Create a detailed study plan for:

        {user_input}

        Include:
        - Daily schedule
        - Important topics
        - Revision strategy
        - Time management
        """
    elif option == "Interview Question Generator":
       prompt = f"""
       Generate interview questions for:

      {user_input}

       Include:
       - Basic questions
       - Technical questions
       - HR questions
       """
    elif option == "Email Writer":
       prompt = f"""
       Write a professional email regarding:

       {user_input}

       Include:
       - Subject
       - Greeting
       - Main content
       - Closing
       """

            
    st.subheader("Generated Prompt")
    st.code(prompt)
    st.markdown("---")
    st.write("Made using Python + Streamlit")