from stt import speech_to_text
from llm import process_text
from diarization import get_speakers
from database import insert_data
from config import AUDIO_FILE

def main():
    print("Processing Audio...")

    # Step 1: Speech to Text
    text = speech_to_text(AUDIO_FILE)
    print("Raw Text:", text)

    # Step 2: LLM Processing
    processed = process_text(text)
    print("Processed Text:", processed)

    # Step 3: Speaker Detection
    speakers = get_speakers(AUDIO_FILE)

    for speaker, start, end in speakers:
        print(f"{speaker}: {start}-{end}")
        insert_data(speaker, processed)

    print("Done!")

if __name__ == "__main__":
    main()