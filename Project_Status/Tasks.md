git creation repo

git intial commit

project strtucure

venv creation

.gitignore


ffmpeg installed and tested with audio as well and sound recoding is also going well at 16Hz

cmd command to record: 
```
 ffmpeg -f dshow -i audio="Microphone Array (2- Realtek(R) Audio)" -t 5 -ac 1 -ar 16000 -c:a pcm_s16le sounds/mic_test_16k.wav
```


