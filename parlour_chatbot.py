from fastapi import FastAPI
from pydantic import BaseModel
from langchain_google_genai import GoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.document_loaders import TextLoader
import os

# Initialize FastAPI
app = FastAPI()

# Gemini API key
os.environ["GOOGLE_API_KEY"] = "AIzaSyALy8Ke3PylamI-PmN502eUh9DG34PrEQE"

# Load Gemini model
model = GoogleGenerativeAI(model="gemini-2.5-flash")

# Prompt template
prompt = PromptTemplate(
    template="You are a helpful assistant. Provide the answer based on the following {content}",
    input_variables=["content"]
)

# Output parser
parser = StrOutputParser()

# Load document
loader = TextLoader("Monalisha Celeste Beauty Atelier.txt", encoding="utf8")
data = loader.load()

text_content = []
for d in data:
    text_content.append(d.page_content)

# Create chain
chain = prompt | model | parser


# Request body model
class QuestionRequest(BaseModel):
    question: str


# Root endpoint
@app.get("/")
def home():
    return {"message": "Beauty Atelier AI Chatbot running"}

# Chat endpoint
@app.post("/ask")
def ask_question(request: QuestionRequest):

    prompt_content = f"{text_content}\n\nQuestion: {request.question}"

    response = chain.invoke({"content": prompt_content})

    return {
        "question": request.question,
        "answer": response
    }