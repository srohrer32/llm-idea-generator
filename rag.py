import pandas as pd
from dotenv import load_dotenv
from langchain.prompts import PromptTemplate
from langchain.schema import Document
from langchain.schema.output_parser import StrOutputParser
from langchain.schema.runnable import RunnablePassthrough
from langchain_community.vectorstores import FAISS
from langchain_core.runnables import RunnableSerializable
from langchain_openai import OpenAIEmbeddings, ChatOpenAI


def setup() -> RunnableSerializable[str, str]:
    # Load environment variables (including OPENAI_API_KEY)
    load_dotenv()

    # 1. Load and Prepare the CSV Data
    df = pd.read_csv("data/analyst_ratings_aapl.csv")  # Replace with your CSV file path

    # Create a 'content' column for embeddings (adjust based on your CSV structure)
    df['content'] = df.apply(lambda row: f"Article Title: {row['title']}", axis=1)

    # Convert DataFrame rows to LangChain Document objects
    documents = [Document(page_content=row['content'], metadata={"Stock": row['stock'], "Date": row['date']}) for _, row
                 in df.iterrows()]

    # 2. Generate Embeddings and Create a Vector Store
    embeddings = OpenAIEmbeddings()
    vectorstore = FAISS.from_documents(documents, embeddings)
    retriever = vectorstore.as_retriever()

    # 3. Define the LLM and Prompt
    llm = ChatOpenAI(model="gpt-5-nano", temperature=0)

    template = """You are a helpful assistant. Use the following context to answer the user's question.
    If you don't know the answer, just say that you don't know, don't try to make up an answer.

    Context:
    {context}

    Question: {question}
    """
    prompt = PromptTemplate.from_template(template)

    # 4. Create the RAG Chain
    rag_chain: RunnableSerializable[str, str] = (
            {"context": retriever, "question": RunnablePassthrough()} | prompt | llm | StrOutputParser())

    return rag_chain
