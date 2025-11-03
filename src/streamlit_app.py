import streamlit as st
import requests


API_URL = 'http://localhost:8000/api/query'


st.title('RAG Demo')
q = st.text_input('Ask anything about the corpus')
if st.button('Search') and q:
    with st.spinner('Querying...'):
        res = requests.post(API_URL, json={'q': q}).json()
        st.subheader('Answer')
        st.write(res.get('answer'))
        st.subheader('Sources returned')
        st.json(res.get('sources'))