
# import subprocess

# def verify_ffmpeg():
#     try:
#         result = subprocess.run(
#             ["ffmpeg", "-version"],
#             capture_output=True,
#             text=True,
#             check=True
#         )

#         print("FFmpeg is successfully connected with Python!")
#         print("\nFFmpeg Version Information:")
#         print(result.stdout.splitlines()[0])

#     except FileNotFoundError:
#         print("ERROR: FFmpeg was not found.")
#         print("Check your Windows PATH.")

#     except subprocess.CalledProcessError as error:
#         print("FFmpeg execution failed:")
#         print(error.stderr)


# if __name__ == "__main__":
#     verify_ffmpeg()


import os
import shutil
import subprocess


# Add FFmpeg to the current Python process PATH
os.environ["PATH"] = r"C:\ffmpeg\bin" + os.pathsep + os.environ["PATH"]
print("Checking FFmpeg from Python...\n")

# 1. Check whether Python can locate FFmpeg
ffmpeg_path = shutil.which("ffmpeg")

print("FFmpeg location:", ffmpeg_path)

# 2. Check whether Python can see the PATH
print("\nPython PATH:")
print(os.environ.get("PATH", "PATH not found"))

# 3. Check whether the executable exists directly
direct_path = r"C:\ffmpeg\bin\ffmpeg.exe"

print("\nDirect file exists:", os.path.exists(direct_path))

# 4. Try executing FFmpeg using its full path
if os.path.exists(direct_path):
    result = subprocess.run(
        [direct_path, "-version"],
        capture_output=True,
        text=True
    )

    print("\nDirect execution return code:", result.returncode)

    if result.returncode == 0:
        print("SUCCESS: Python can execute FFmpeg!")
        print(result.stdout.splitlines()[0])
    else:
        print("Execution error:", result.stderr)
