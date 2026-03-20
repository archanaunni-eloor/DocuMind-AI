import streamlit as st
import os
from google import genai
from pypdf import PdfReader

# --- Page Config ---
st.set_page_config(page_title="PDF AI Analyzer", layout="wide")
st.title("🧠 DocuMind AI: Your Universal PDF Assistant")
st.sidebar.title("⚙️ Settings")
# --- 1. API Key Setup ---
#api_key = st.sidebar.text_input("Enter your Gemini API Key:", type="password")
api_key = None

try:
    # For online
    if "GOOGLE_API_KEY" in st.secrets:
        api_key = st.secrets["GOOGLE_API_KEY"]
except:
    # For local supress error
    pass

# For local
if not api_key:
    api_key = "**" # local
# --- Sidebar Profile  ---
st.sidebar.markdown("---") 
st.sidebar.subheader("👨‍💻 About Developer")
st.sidebar.markdown("**Professional Data Analyst**")

# Give original links
st.sidebar.markdown("[🔗 LinkedIn Profile](https://www.linkedin.com/in/unni-r-b09398a7)")
st.sidebar.markdown("[📁 GitHub Projects](https://github.com/archanaunni-eloor)")

st.sidebar.info("""
This app (DocuMind AI) allows you to extract information from any PDF file 
and simplify complex sections instantly.
""")
st.sidebar.markdown("---") 
st.sidebar.info("""
Disclaimer:This app uses a free-tier API key. If you encounter a 'Quota Exceeded' error, please wait a minute and try again.
""")
if api_key:
    client = genai.Client(api_key=api_key)

    # --- 2. File Upload ---
    uploaded_file = st.file_uploader("Upload any PDF (Notes, Reports, Documents)", type="pdf")

    if uploaded_file:
        # Text read from PDF
        reader = PdfReader(uploaded_file)
        full_text = ""
        for page in reader.pages:
            full_text += page.extract_text()
        
        st.success("PDF loaded successfully!")

        # --- 3. Chat Interface ---
        st.divider()
        query = st.text_input("Ask a question about this document:")

        if query:
            with st.spinner("Analyzing..."):
                try:
                    # 
                    # 
                    prompt = f"""
                    You are a helpful assistant. Use the following context to answer the user's question.
                    
                    Context:
                    {full_text[:50000]} # First 50,000 Letters only considered (Limit )

                    Question: {query}
                    """
                    
                    response = client.models.generate_content(
                        model="gemini-2.0-flash", 
                        contents=prompt
                    )
                    
                    st.subheader("AI Response:")
                    st.write(response.text)
                except Exception as e:
                    # if quata limit occurs change to Lite model
                    if "429" in str(e):
                        st.warning("Daily limit exceeded for 2.0-flash. Trying Lite version...")
                        response = client.models.generate_content(
                            model="gemini-flash-lite-latest",
                            contents=prompt
                        )
                        st.write(response.text)
                    else:
                        st.error(f"Error: {e}")
else:
    st.info("Please enter your API Key in the sidebar to begin.")
