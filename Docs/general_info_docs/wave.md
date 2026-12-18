Python's built-in wave library lets us read information from WAV audio files.

| Method | Purpose |
|---|---|
| `wave.open()` | Opens the WAV file |
| `getnframes()` | Returns the number of audio frames |
| `getframerate()` | Returns the sample rate |
| `getnchannels()` | Returns the number of channels |
| `getsampwidth()` | Returns sample width in bytes |

with wave.open(str(audio_path), "rb") as wav_file:

- wave.open() → Opens a WAV file.
- str(audio_path) → Converts the Path object into a string.
- "rb" → Opens the file in read-binary mode.
- as wav_file → Stores the opened WAV file object in wav_file.
- with → Automatically closes the file when we finish.

2. What is an audio frame?
Imagine your audio contains sound samples.

A frame contains one sample for each audio channel at a particular moment.

For example:
- Mono audio: 1 sample per frame.
- Stereo audio: 2 samples per frame.
For our project, we use mono audio at 16,000 Hz.

That means 16,000 audio frames per second.
3. Your next step
Inside the with block, write:

frame_count = wav_file.________()

Hint: The method name is getnframes().

Then check:
if frame_count <= 0: