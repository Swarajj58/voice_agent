import torch
from kokoro import KPipeline
import soundfile as sf



def load_tts_model(device="cpu",lang_code="a"):
    model = KPipeline(device=device,lang_code=lang_code)

    return model

def generate_speech(tts_pipeline, text, output_path, voice="af_heart"):
    generator = tts_pipeline(text, voice=voice)

    audio_chunks = []

    for gs, ps, audio in generator:
        audio_chunks.append(audio.cpu())

    # Combine audio chunks
    audio = torch.cat(audio_chunks)

    audio_np = audio.numpy()

    sf.write(str(output_path), audio_np, 24000)

    return output_path


# text = "Hi, my name is Swaraj. Tell me what machine learning is. Apart from that swaraj is so sooo... cute and hadsome!!! what about you?"
# pipeline = load_tts_model()
# generator = pipeline(
#     text,
#     voice="af_heart"
# )

# print(generator)

# for gs,ps,audio in generator:
#     print(gs)
#     print(ps)
#     print(type(audio))
#     print(audio.shape)
#     print(audio.dtype)

# audio_np = audio.cpu().numpy()
# sf.write("test_output1.wav", audio_np, 24000)