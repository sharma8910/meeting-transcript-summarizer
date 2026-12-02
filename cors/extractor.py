from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from langchain_core.runnables import RunnablePassthrough, RunnableLambda

import os 

def get_llm():
  return ChatGoogleGenerativeAI(model = "gemini-2.5-flash" , google_api_key = os.getenv("GOOGLE_API_KEY") , temperature = 0.3)

def build_chain(system_prompt : str):
  llm = get_llm()

  return (
    RunnablePassthrough() | RunnableLambda(lambda X : {"text" : X}) | ChatPromptTemplate.from_messages([
      ("system" , system_prompt),
      ("human" , "{text}"),
    ]) | llm | StrOutputParser()

  )

def extract_action(transcript : str) -> str:
   chain = build_chain(
     """You are the expert meeting analyst .From the meeting transcript, extract all action items.For each provide: \n -Task description \n -owner (who is responsible) \n -Deadline (if mentioned )  Format as number list . If none found return no action found"""
   )
   return chain.invoke(transcript)

def extract_Key_decision(transcript : str) -> str:
   chain = build_chain(
     """You are the expert meeting analyst .From the meeting transcript, extract all key decision made . Format as a number list . IF none found return no key descision found"""
   )
   return chain.invoke(transcript)

def extract_questions(transcript : str) -> str:
   chain = build_chain(
     """From meeting transcript, extract all unressolved question and make it in bullet point  format should be numberd list If none found return none question found"""
   )
   return chain.invoke(transcript)





















