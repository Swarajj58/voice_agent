import torch
from kokoro import KPipeline
import soundfile as sf



def load_tts_model(device="cpu",lang_code="a"):
    model = KPipeline(device=device,lang_code=lang_code)

    return model


text = "Hi, my name is Swaraj. Tell me what machine learning is. Apart from that swaraj is so sooo... cute and hadsome!!! what about you?"
pipeline = load_tts_model()
generator = pipeline(
    text,
    voice="af_heart"
)

print(generator)

for gs,ps,audio in generator:
    print(gs)
    print(ps)
    print(type(audio))
    print(audio.shape)
    print(audio.dtype)

audio_np = audio.cpu().numpy()
sf.write("test_output1.wav", audio_np, 24000)