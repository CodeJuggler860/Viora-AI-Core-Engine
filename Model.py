from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from tools import get_top_pubmed_papers, get_top_arxiv_papers, skin_cancer_cnn_predictor, skin_cancer_predictor
from Prompt import ManagerPrompt, WorkerPrompt
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))

# Base configuration for OpenRouter
OPENROUTER_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_URL = os.getenv("OPENROUTER_BASE_URL")
FREE_MODEL = "openai/gpt-oss-120b:free"

Manager = ChatOpenAI(
    model=FREE_MODEL,
    openai_api_key=OPENROUTER_KEY,
    openai_api_base=OPENROUTER_URL,
)

# 2. Evaluator LLM
Evaluator = ChatOpenAI(
    model=FREE_MODEL,
    openai_api_key=OPENROUTER_KEY,
    openai_api_base=OPENROUTER_URL,
)

# 3. Worker LLM
Worker = ChatOpenAI(
    model=FREE_MODEL,
    openai_api_key=OPENROUTER_KEY,
    openai_api_base=OPENROUTER_URL,
)

tools = [get_top_pubmed_papers, get_top_arxiv_papers, skin_cancer_predictor, skin_cancer_cnn_predictor]

Worker_with_tools = WorkerPrompt | Worker.bind_tools(
    tools,
    tool_choice="any",
    parallel_tool_calls=True
)

# If your main.py specifically needs to call 'Manager()', 
# this class is here for compatibility, but Utility.py will use the variable above.
class ManagerClass:
    def __init__(self):
        self.llm = Manager