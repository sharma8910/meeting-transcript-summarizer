import yt_dlp
from pydub import AudioSegment
import os
from typing import Any

DOWNLOAD_URL = 'downloads'
os.makedirs(DOWNLOAD_URL,exist_ok= True)

def download_youtube_audio(url :str) -> str:
  output_path = os.path.join(DOWNLOAD_URL, "%(title)s.%(ext)s")
  ydl_opts: Any = {
    "format": "bestaudio/best",
    "outtmpl": output_path,
   
    "postprocessors": [
      {
        "key": "FFmpegExtractAudio",
        "preferredcodec": "wav",
        "preferredquality": "192",
      }
    ],
    "quiet":   True,
  }
  with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    info = ydl.extract_info(url, download=True)
    filename = ydl.prepare_filename(info).replace(".webm", ".wav").replace(".m4a", ".wav")
  return filename



def convert_to_wav(input_path: str) -> str:
   """Converts an audio file to WAV format using pydub."""
   output_path = os.path.splitext(input_path)[0] + "_converted.wav"
   audio = AudioSegment.from_file(input_path)
   audio = audio.set_channels(1).set_frame_rate(16000)
   audio.export(output_path, format="wav")
   return output_path


def   chunks_audio(wav_path : str , chunk_size : int = 10) -> list:

  audio = AudioSegment.from_wav(wav_path)
  chunk_ms = chunk_size * 60 * 1000  # chunk size in milliseconds
  chunks = []

  for i , start in enumerate(range(0, len(audio), chunk_ms)):
    chunk = audio[start : start + chunk_ms]
    chunk_path = f"{wav_path}_chunk_{i}.wav"
    chunk.export(chunk_path , format = "wav")

    chunks.append(chunk_path)

  return chunks


def process_input(source : str) -> list:
  if source.startswith("http://") or source.startswith("https://"):
    print("DETECTED YT ")
    downloaded = download_youtube_audio(source)
    wav_path = convert_to_wav(downloaded)
  else:
    print("local file convert to WAV")
    wav_path = convert_to_wav(source)

  print("chunking audio")
  chunks = chunks_audio(wav_path)
  print(f"AUdio ready - {len(chunks)} chunks created")
  return chunks 













