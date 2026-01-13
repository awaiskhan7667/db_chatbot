import streamlit as st
import os
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import SQLDatabaseToolkit, create_sql_agent

# Load OpenAI API key
load_dotenv()

st.set_page_config(page_title="🗄️ Database Chatbot", layout="wide")
st.title("🗄️ Database Chatbot")
st.write("Ask natural language questions and get answers from your SQL database!")

# Initialize LLM
llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)

# Connect to your database
db = SQLDatabase.from_uri("sqlite:///db/database.db")  # Change path if needed
toolkit = SQLDatabaseToolkit(db=db, llm=llm)

# Create SQL agent
agent_executor = create_sql_agent(llm=llm, toolkit=toolkit, verbose=True)

# Session state to keep chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# User input
query = st.text_input("Ask something about your database:")

if st.button("Send") and query:
    with st.spinner("🤖 Thinking..."):
        # Run the agent
        response = agent_executor.invoke(query)
        # Save to chat history
        st.session_state.chat_history.append({"query": query, "response": response})

# Display chat history
for chat in st.session_state.chat_history:
    st.markdown(f"**You:** {chat['query']}")
    st.markdown(f"**AI:** {chat['response']}")
    st.markdown("---")
