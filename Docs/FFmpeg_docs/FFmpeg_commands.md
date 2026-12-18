The FFmpeg command needs these arguments:

| Argument | Purpose |
|---|---|
| `ffmpeg` | Runs FFmpeg |
| `-f` | Specifies the input format |
| `dshow` | Windows DirectShow audio input |
| `-i` | Specifies the input device |
| `-t` | Recording duration |
| `-ac` | Number of audio channels |
| `-ar` | Audio sample rate |
| Output path | Where the WAV file will be saved |


| FFmpeg argument | Purpose |
|---|---|
| `-i` | Input audio file |
| `-ac 1` | Convert to mono |
| `-ar 16000` | Set sample rate |
| `-c:a pcm_s16le` | Set 16-bit PCM encoding |
| Output path | Where to save the converted WAV |