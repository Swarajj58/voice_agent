What is Whisper?

Whisper is an automatic speech recognition (ASR) model developed by OpenAI.

Its job is simple:

Audio input → Speech recognition → Text output
For example:
- Input: You say, "I want to build a voice assistant."
- Whisper processes the audio.
- Output: "I want to build a voice assistant."
What is faster-whisper?
faster-whisper is an optimized implementation of Whisper.

It uses CTranslate2 to run Whisper models efficiently, including on CPUs.
Understand the model sizes
Whisper comes in different sizes:

| Model | Speed | Accuracy |
|---|---|---|
| Tiny | Very fast | Lower |
| Base | Fast | Good |
| Small | Moderate | Better |
| Medium | Slower | Higher |
| Large | Slowest | Highest |

| Property | float32 | int8 |
|---|---:|---:|
| Bits per value | 32 | 8 |
| Memory usage | Higher | Lower |
| Numerical precision | Higher | Lower |
| CPU efficiency | Depends on hardware | Often better |


| Model | Relative speed | Accuracy potential | CPU requirements |
|---|---|---|---|
| tiny | Very fast | Lowest | Very low |
| base | Fast | Basic | Low |
| small | Moderate | Better | Moderate |
| medium | Slower | Higher | High |
| large-v3 | Slowest | Highest potential | Very high |
| distil-large-v3 | Faster than large | High | Moderate–High |