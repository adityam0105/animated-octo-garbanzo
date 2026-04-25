from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv
import os
load_dotenv()
# Set your Gemini API Key
print(os.environ.get("GOOGLE_API_KEY"))

# Initialize Gemini modelS
llm = ChatGoogleGenerativeAI(model="gemini-flash-latest")

# Send prompt
response = llm.invoke([HumanMessage(content="Hello World")])

# Print output
print(response.content)