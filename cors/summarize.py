from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.runnables import RunnablePassthrough, RunnableLambda

import os

def get_llm():
  return ChatGoogleGenerativeAI(model = "gemini-2.5-flash" , google_api_key = os.getenv("GOOGLE_API_KEY") , temperature = 0.3)


def split_transcript(transcript : str) -> list:
  splitter = RecursiveCharacterTextSplitter(
    chunk_size = 3000,
    chunk_overlap = 200,
  )

  return splitter.split_text(transcript)


def summarize(transcript : str) -> str:
  llm = get_llm()

  map_prompt = ChatPromptTemplate.from_messages(
    [
      ("system" , "Summarize the portion of a meeting trascript concisely."),
      ("human" , "{text}"),
    ]
  )

  map_chain = map_prompt | llm | StrOutputParser()

  chunks = split_transcript(transcript)

  chunk_summarize = [map_chain.invoke({"text" : chunk}) for chunk in chunks ]

  combined = "\n\n" .join(chunk_summarize)

  combined_prompt = ChatPromptTemplate.from_messages(
    [
      ("system" , "you are an expert summarizer . combine all the partion summarize"
      "into one final best summary in bullet points ",
      ),
    
      ("human" , "{text}"),
    ]
  )

  combined_chain = ( RunnablePassthrough() | RunnableLambda(lambda x : {"text": x}) | combined_prompt | llm | StrOutputParser() )

  return combined_chain.invoke(combined)


def generate_title ( transcript : str) -> str:
  llm = get_llm()

  tittle_chain = (
      RunnablePassthrough() | RunnableLambda(lambda x : {"text" : x}) | ChatPromptTemplate.from_messages([
         (
           "system" , 
            "Based on the given summary or the transcript generate a short title "
            " (max of 8 words). only return the tiltle nothing else ",
          ),
            ("human" , "{text}"),

            ])
       | llm 
       | StrOutputParser()
  )
  return tittle_chain.invoke(transcript[:2000])










