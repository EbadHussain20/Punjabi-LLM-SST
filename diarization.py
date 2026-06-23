from pyannote.audio import Pipeline

def get_speakers(audio_path):
    pipeline = Pipeline.from_pretrained("pyannote/speaker-diarization")
    diarization = pipeline(audio_path)

    speakers = []
    for turn, _, speaker in diarization.itertracks(yield_label=True):
        speakers.append((speaker, turn.start, turn.end))

    return speakers