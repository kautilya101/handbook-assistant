from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser


def build_rag_chain(vectorstore):
  """Build a RAG execution chain"""
  retriever = vectorstore.as_retriever(
    search_kwargs={"k": 5},
    search_type="similarity"
  )

  llm = ChatOllama(
    model="gemma4:e4b",
    num_ctx=8192,
    temperature=0
  )

  tempalate = """Answer the question based on the following context {context} 
  Question: {question}
  """

  prompt = ChatPromptTemplate.from_template(tempalate)

  def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

  rag_chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt
    | llm 
    | StrOutputParser()
  )

  return rag_chain