# Meeting Transcript Summarizer

An AI assistant that turns a meeting recording into a transcript, summary, action items, and a chat you can ask questions to.

## Features

- Accepts a YouTube URL or an audio/video file as input
- Transcribes the meeting locally with OpenAI Whisper
- Summarizes the full meeting in bullet points
- Extracts action items with owner and deadline
- Extracts key decisions made in the meeting
- Extracts open questions and follow-ups
- Chat with your meeting using RAG + ChromaDB
- Exports the full report as PDF or text

## Tech stack

- Python
- OpenAI Whisper (local transcription)
- yt-dlp (audio from YouTube links)
- LangChain + LCEL (pipelines and RAG)
- Gemini (LLM for summaries, extraction, and chat)
- Hugging Face embeddings (run locally)
- ChromaDB (vector store)

## Setup

1. Clone the repo

   ```
   git clone <your-repo-link>
   cd <repo-folder>
   ```

2. Install dependencies

   ```
   uv sync
   ```

3. Create a `.env` file and add your Gemini API key

   ```
   GOOGLE_API_KEY=your_key_here
   ```

## Usage

```
python main.py
```

Give a YouTube URL or a local audio/video file, then pick what you want: summary, action items, decisions, open questions, chat, or export.

## Notes

- `downloads/` and `vector_db/` are created locally and are not pushed to GitHub.
- Never commit your `.env` file.