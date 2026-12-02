import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
from cors.vector_str import build_vecStore, load_vector ,get_retrivers

def get_llm():
  return ChatGoogleGenerativeAI(
    model = "gemini-2.5-flash" , google_api_key = os.getenv("GOOGLE_API_KEY") , temperature = 0.3
    )

def format_docs(docs):
  return "\n\n".join([doc.page_content for doc in docs])

def build_rag_chain(transcript : str):
   vector_store = build_vecStore(transcript)
   retriver = get_retrivers(vector_store)
   llm = get_llm()

   prompt = ChatPromptTemplate.from_messages(
     [(
       "system",
       """you are an expert meetng assistant . Answer the user's question based ONLY on the meeting or the vedio transcript context provided below. if the answer is not found in the context ,say : "couldnt find the topic" be concise and precise Context from meeting transcript: {context}""",
     ),(
       ("human" ,"{question}")
     )] 
   )
   rag_chain = (
     {
       "context" : retriver| RunnableLambda(format_docs), 
       "question" : RunnablePassthrough(),
     }
     |prompt | llm | StrOutputParser() 
   )

   return rag_chain

def load_rag_chain():
  vector_store = load_vector()
  retriver = get_retrivers(vector_store)
  llm = get_llm()
  
  prompt = ChatPromptTemplate.from_messages(
       [(
         "system",
         """you are an expert meetng assistant . Answer the user's question based ONLY on the meeting or the vedio transcript context provided below. if the answer is not found in the context ,say : "couldnt find the topic" be concise and precise Context from meeting transcript: {context}""",
       ),(
         ("human" ,"{question}")
       )] 
     )
  rag_chain = (
       {
         "context" : retriver| RunnableLambda(format_docs), 
         "question" : RunnablePassthrough(),
       }
       |prompt | llm | StrOutputParser() 
     )
  
  return rag_chain

def ask_quetion(rag_chain ,question : str) -> str:
  print(f"question : {question}")
  answer = rag_chain.invoke(question)
  print(f"ans : {answer}")
  return answer

























