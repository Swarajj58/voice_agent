"""
Sub-Phase 1.1B (Dual STT Adapter): Connect both Groq Whisper (cloud) and faster-whisper (local CPU) behind a single clean interface so both accept an audio file path and return transcribed text plus processing time in milliseconds.

"""

from faster_whisper import WhisperModel
from pathlib import Path

def load_stt_model(
    model_size: str = "base",
    device: str = "cpu",
    compute_type: str = "int8"
):

    model = WhisperModel(
        model_size,
        device=device,
        compute_type=compute_type
    )

    return model


stt_model = load_stt_model()

def transcribe_audio(stt_model,audio_file: Path):

    segments,info = stt_model.transcribe(str(audio_file))
    print("Detected language:", info.language)
    print("Language probability:", info.language_probability)
    transcribe_text = []
    for segments in segments:
        transcribe_text.append(segments.text.strip())
    final_text = " ".join(transcribe_text)
    return final_text


audio_path = Path(r"C:\Users\swara\Downloads\voice-to-voice\sounds\converted_sounds\swaraj_speaks_1.wav")

transcript = transcribe_audio(stt_model, audio_path)
print(transcript)