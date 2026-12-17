import subprocess
import pathlib
import time



RECORD_DURATION = 5
SAMPLE_RATE= 16000
CHANNELS = 1
OUTPUT_FORMAT = ".wav"
OUTPUT_DIR = "sounds"
OUTPUT_FILE_NAME = "testing_recording_by_python"

new_folder = pathlib.Path(OUTPUT_DIR)

new_folder.mkdir(exist_ok=True)

file = OUTPUT_FILE_NAME+OUTPUT_FORMAT

FULL_PATH = new_folder / file

ffmpeg_command = [
    "ffmpeg",
    "-f",
    "dshow",
    "-i",
    "audio=Microphone Array (2- Realtek(R) Audio)",
    "-t",
    str(RECORD_DURATION),
    "-ac",
    str(CHANNELS),
    "-ar",
    str(SAMPLE_RATE),
    str(FULL_PATH)


]

res = subprocess.run(ffmpeg_command)
print(res)