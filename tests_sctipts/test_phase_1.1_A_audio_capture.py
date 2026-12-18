"""
Sub-Phase 1.1A (Audio Capture & Normalization): Build an input handler that captures microphone audio or accepts a short audio clip, converts it to 16 kHz mono WAV format via FFmpeg, and rejects empty or near-silent recordings.

Now the intial functions are done


"""


import subprocess
import time
from pathlib import Path
import os
import wave
import numpy as np

def create_output_directory(OUTPUT_DIR: Path)->Path:
    """
    purpose: creating the output dir
    Arg: OUTPUT_DIR
    input output_dir name if exist ok else it will create
"""

    if Path(OUTPUT_DIR).exists():
        return Path(OUTPUT_DIR).resolve()

    else:
        Path(OUTPUT_DIR).mkdir(exist_ok=True,parents=True)
        return Path(OUTPUT_DIR).resolve()


def record_audio(output_dir:str,output_file_name: str)->str:

    """
    purpose : Capture auido from microphone and save it as a WAV file.
    Arg: output_dir, output_file_name

    input: output dir name and file name

    returns: recorded path where file is saved

    """
    OUTPUT_FORMAT = ".wav"  
    FULL_PATH = output_dir / str(output_file_name+OUTPUT_FORMAT)
    RECORD_DURATION = 5
    SAMPLE_RATE= 16000
    CHANNELS = 1
      


    try:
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

        subprocess.run(ffmpeg_command,check=True)
        return FULL_PATH.resolve()
    except subprocess.CalledProcessError as error:
        raise RuntimeError("Unable to record sound") from error

def convert_audio(input_path: Path, output_dir: Path) -> Path:
    """
    Purpose:
        Convert an audio file into standard WAV format.

    Args:
        input_path: Source audio file path.
        output_dir: Directory where converted audio will be stored.

    Returns:
        Absolute path of the converted WAV file.
    """

    # 1. Validate input file
    if not input_path.exists():
        raise FileNotFoundError(f"Input audio file not found: {input_path}")

    # 2. Create output directory if it doesn't exist
    output_dir.mkdir(parents=True, exist_ok=True)

    # 3. Generate destination file path
    output_path = output_dir / f"{input_path.stem}.wav"

    # 4. Construct FFmpeg command
    ffmpeg_command = [
        "ffmpeg",
        "-i", str(input_path),
        "-ac", "1",
        "-ar", "16000",
        "-c:a", "pcm_s16le",
        str(output_path)
    ]

    # 5. Execute FFmpeg
    try:
        subprocess.run(ffmpeg_command, check=True)

        return output_path.resolve()

    except subprocess.CalledProcessError as error:
        raise RuntimeError("Unable to convert audio") from error
        
def validate_audio_file(audio_path: Path)->bool:
    """
    Purpose : This function checks whether the converted audio file is valid before we send it to Whisper.
    Arge : audio file path

    We will check three things:
        1. Does the file exist?
        2. Is the file size greater than zero?
        3. Does the WAV file contain actual audio frames?

        """
    if not Path(audio_path).exists():
        raise FileNotFoundError("File path does not exist for validation")
    if Path(audio_path).stat().st_size <=0:
        raise ValueError("File Size is not valide for validation")
    with wave.open(str(audio_path),"rb") as wav_file:
        frame_count = wav_file.getnframes()

        if frame_count<=0:

            raise ValueError("File WAV contains zero frames for validation")
    
    return True

def calcualte_rms(audio_path: Path)->float:
    """
    purpose: We use it to identify recordings that are completely silent or nearly silent.
    Args: audio_path

"""
    with wave.open(str(audio_path),"rb") as wav_file:
        frame_count = wav_file.getnframes()
        r_frames = wav_file.readframes(frame_count)
    arr = np.frombuffer(r_frames,dtype=np.int16).astype(np.float32)
    rms = np.sqrt(np.mean(np.square(arr)))
    return rms



def is_audio_silent(rms: float, threshold: float = 150) -> bool:
    """
    Purpose:
        Determine whether an audio recording is silent or near-silent.

    Args:
        rms: RMS value calculated from the audio recording.
        threshold: Minimum acceptable RMS value.

    Returns:
        True if silent, False otherwise.

    | RMS | Return value |
    |---:|---|
    | 60 | `True` (silent) |
    | 100 | `True` (silent) |
    | 150 | `False` (not silent) |
    | 510 | `False` (not silent) |
    | 990 | `False` (not silent) |

    | Test | RMS | Interpretation |
    |---|---:|---|
    | 1. Complete silence | 60.58 | Background noise / microphone noise |
    | 2. Normal speaking | 510.87 | Normal speech |
    | 3. Loud office voice | 990.33 | Louder speech |
    | 4. Very loud speech | 2245.40 | Strong speech |

    """

    if rms < threshold:
        return True
    else:
        return False


# new_folder = Path(OUTPUT_DIR)

# new_folder.mkdir(exist_ok=True)

# file = OUTPUT_FILE_NAME+OUTPUT_FORMAT

# FULL_PATH = new_folder / file

# FILE_CHECK = Path(FULL_PATH)

# if not FILE_CHECK.exists():

    # try:
    #     ffmpeg_command = [
    #                 "ffmpeg",
    #                 "-f",
    #                 "dshow",
    #                 "-i",
    #                 "audio=Microphone Array (2- Realtek(R) Audio)",
    #                 "-t",
    #                 str(RECORD_DURATION),
    #                 "-ac",
    #                 str(CHANNELS),
    #                 "-ar",
    #                 str(SAMPLE_RATE),
    #                 str(FULL_PATH)


    #             ]

    #     res = subprocess.run(ffmpeg_command,check=True)
    #     print("Sound Recorded sucessfully")
    # except subprocess.CalledProcessError as error:
    #     raise RuntimeError("Unable to record sound") from error


#     if FILE_CHECK.stat().st_size <=0:
#         raise RuntimeError("File size is 0 bytes")
        


# else:
#     print("File is already present")
#     print(FILE_CHECK.stat().st_size)
out_dir = create_output_directory("sounds")

res = record_audio(out_dir, "testing_file_func_5")
print(res)

converted_dir = out_dir / "converted_sounds"

res2 = convert_audio(res, converted_dir)
print(res2)

validation = validate_audio_file(res2) 

rms = calcualte_rms(res2)
print(rms)

slient = is_audio_silent(rms,150)

print(slient)