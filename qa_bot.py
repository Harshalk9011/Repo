# qa_bot.py
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.chat_models import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

# load .env
load_dotenv()  
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise RuntimeError("Set OPENAI_API_KEY in .env")

# 1) LLM setup (chat model)
llm = ChatOpenAI(openai_api_key=OPENAI_API_KEY, temperature=0.2, model_name="gpt-3.5-turbo")

# 2) Prompt template
prompt = PromptTemplate(
    input_variables=["question"],
    template="You are a helpful AI assistant. Answer clearly and concisely.\n\nQuestion: {question}\n\nAnswer:"
)

# 3) Create chain
chain = LLMChain(llm=llm, prompt=prompt)

# 4) Run once (simple)
if __name__ == "__main__":
    print("Type a question (or 'quit' to exit):")
    while True:
        q = input("Q> ").strip()
        if q.lower() in ("quit", "exit"):
            break
        a = chain.run(question=q)
        print("A>", a)

