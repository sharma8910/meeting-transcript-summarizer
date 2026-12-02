from utils.audio_processor import process_input
from cors.transcriber import transcribe_all


url = "https://www.youtube.com/watch?v=4uvq8Cz3A7Y"

chunks = process_input(url)

transcript = transcribe_all(chunks)

print("\n========== FINAL TRANSCRIPT ==========")
print(transcript)