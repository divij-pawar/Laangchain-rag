import streamlit as st
import requests

# ------------------------------
# Config
# ------------------------------
API_URL = 'http://localhost:8000/api/query'

# Page setup
st.set_page_config(
    page_title="RAG Demo",
    layout="centered",
    initial_sidebar_state="expanded"
)

# ------------------------------
# Sidebar
# ------------------------------
with st.sidebar:
    st.header("RAG Demo")
    st.write("""
        This demo uses a Retrieval-Augmented Generation (RAG) system.
        Ask any question related to the corpus and get answers along with sources.
    """)
    st.markdown("---")
    st.write("Developed by Divij Pawar")

# ------------------------------
# Main interface
# ------------------------------
st.markdown("<h1 style='text-align: center; color: #4B8BBE;'> RAG Demo</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: gray;'>Retrieve answers from your knowledge base with sources</p>", unsafe_allow_html=True)

query = st.text_input('Enter your question here:')

if st.button('Search') and query:
    with st.spinner('Querying the model...'):
        try:
            response = requests.post(API_URL, json={'q': query})
            response.raise_for_status()
            res = response.json()
            
            # Display answer
            st.markdown("###  Answer")
            st.info(res.get('answer', 'No answer found.'))
            
            # Display sources
            st.markdown("### Sources")
            sources = res.get('sources', [])
            if sources:
                for i, s in enumerate(sources, start=1):
                    st.markdown(f"**{i}.** {s}")
            else:
                st.write("No sources returned.")
        except requests.exceptions.RequestException as e:
            st.error(f"Error querying the API: {e}")

# ------------------------------
# Footer
# ------------------------------
st.markdown("---")
st.markdown("<p style='text-align: center; color: gray;'>Powered by Streamlit & LangChain</p>", unsafe_allow_html=True)
