import os
import whisper

WHISPER_MODEL = os.getenv("WHISPER_MODEL" , "small")

_model = None

def load_model():
  global _model
  if _model is None:
    print("loading model>>>")
    _model = whisper.load_model(WHISPER_MODEL)
    print("whisper model loaded")

  return _model

def transcribe_chunk(chunk_path :str ) -> str:
    model = load_model()
   

    result = model.transcribe(chunk_path , task = "transcribe")

    text = result["text"]
    return text if isinstance(text, str) else " ".join(str(part) for part in text)

def transcribe_all(chunks : list ) -> str:
   full_transcript = ""

   for i , chunk in enumerate(chunks):
      print(f"Transcribe chunk {i + 1}/{len(chunks)}...")
      text = transcribe_chunk(chunk)
      full_transcript += text + " "

   print ("transcription don")

   return full_transcript.strip() 

















