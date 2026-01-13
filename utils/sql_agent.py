import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import SQLDatabaseToolkit, create_sql_agent

# Load your API key from .env
load_dotenv()

# Initialize your LLM
llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)

# Connect to your SQLite DB
db = SQLDatabase.from_uri("sqlite:///db/database.db")

# Prepare the SQL toolkit
toolkit = SQLDatabaseToolkit(db=db, llm=llm)

# Create the SQL agent
agent_executor = create_sql_agent(
    llm=llm,
    toolkit=toolkit,
    verbose=True
)

print("🤖 Database SQL Agent Ready! Ask questions (type 'exit' to quit):\n")

while True:
    user_query = input("You: ")
    if user_query.lower() == "exit":
        print("👋 Goodbye!")
        break

    # Run the agent
    response = agent_executor.invoke(user_query)
    print("\nAI:", response)
    print("-" * 50)
