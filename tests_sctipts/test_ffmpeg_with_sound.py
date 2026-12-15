
import shutil
import subprocess
from pathlib import Path

# Locate FFmpeg
ffmpeg_path = shutil.which("ffmpeg")
ffprobe_path = shutil.which("ffprobe")

print("FFmpeg:", ffmpeg_path)
print("FFprobe:", ffprobe_path)

if not ffmpeg_path or not ffprobe_path:
    raise RuntimeError("FFmpeg or FFprobe is not available in PATH.")

# Verify recorded audio
audio_file = Path("sounds/test_mic.wav")

if not audio_file.exists():
    raise FileNotFoundError(f"Audio file not found: {audio_file}")

result = subprocess.run(
    [
        ffprobe_path,
        "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        str(audio_file),
    ],
    capture_output=True,
    text=True,
    check=True,
)

print("Recorded audio duration:", result.stdout.strip(), "seconds")
print("FFmpeg and Python integration: SUCCESS")
