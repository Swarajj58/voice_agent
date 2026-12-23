from pathlib import Path


# Record Audio and save it

from test_phase_1_1_A_audio_capture import (
create_output_directory,
record_audio,
convert_audio,
validate_audio_file,
calcualte_rms,
is_audio_silent

    )

from test_1_1b_wisper_flow import (transcribe_audio, load_stt_model)
from prompts.prompt_config import load_prompt
from configs.config import (PROMPT_PROVIDER,
            PROMPT_NAME,
            PROMPT_VERSION)
from test_conversation import Conversation


from ollama_test_script import generate_ollama_response
from test_kokoro import load_tts_model,generate_speech

# out_dir = create_output_directory("sounds")

# res = record_audio(out_dir, "pipeline")
# # print(res)

# converted_dir = out_dir / "converted_sounds"

# res2 = convert_audio(res, converted_dir)
# # print(res2)

# validation = validate_audio_file(res2) 

# rms = calcualte_rms(res2)
# # print(rms)

# slient = is_audio_silent(rms,150)

# # print(slient)

# audio_path = res2

# stt_model = load_stt_model()
# transcript_result = transcribe_audio(stt_model, audio_path)

# user_text = transcript_result["text"]

# conversation = Conversation()
# conversation.add_user_message(user_text)

# result = generate_ollama_response(conversation.get_history())

# assistant_reply = result["reply"]
# conversation.add_assistant_response(assistant_reply)

# tts_pipeline = load_tts_model()

# output_path = out_dir / "response_001.wav"

# audio_path = generate_speech(
#     tts_pipeline,
#     assistant_reply,
#     output_path
# )


from pathlib import Path

# Import your project functions and classes here
# from audio_capture import ...
# from stt import ...
# from ollama_client import ...
# from conversation import ...
# from kokoro_tts import ...
# from prompts.prompt_config import load_prompt
# from config import PROMPT_PROVIDER, PROMPT_NAME, PROMPT_VERSION


def main():

    # 1. Initialize output directories
    out_dir = create_output_directory("sounds")
    converted_dir = out_dir / "converted_sounds"

    # 2. Load system prompt
    print("Loading system prompt...")

    prompt = load_prompt(
        PROMPT_PROVIDER,
        PROMPT_NAME,
        PROMPT_VERSION
    )

    system_prompt = prompt.format(user="Swaraj")

    # 3. Load models only once
    print("Loading Whisper model...")
    stt_model = load_stt_model()

    print("Loading Kokoro model...")
    tts_pipeline = load_tts_model()

    # 4. Initialize conversation with system prompt
    conversation = Conversation(system_prompt)

    # 5. Initialize turn counter
    turn_count = 1

    print("\nVoice assistant is ready.")
    print("Press Ctrl+C to stop.\n")

    while True:

        try:
            print(f"\n--- Turn {turn_count} ---")

            # STEP 1: Record audio
            recorded_path = record_audio(
                out_dir,
                f"input_{turn_count:03d}"
            )

            # STEP 2: Convert audio
            audio_path = convert_audio(
                recorded_path,
                converted_dir
            )

            # STEP 3: Validate audio
            validation = validate_audio_file(audio_path)

            if not validation:
                print("Invalid audio. Skipping this turn.")
                turn_count += 1
                continue

            # STEP 4: Check silence
            rms = calcualte_rms(audio_path)
            silent = is_audio_silent(rms, 150)

            if silent:
                print("No meaningful audio detected. Try again.")
                turn_count += 1
                continue

            # STEP 5: Speech to text
            transcript_result = transcribe_audio(
                stt_model,
                audio_path
            )

            user_text = transcript_result["text"].strip()

            if not user_text:
                print("No speech transcription detected.")
                turn_count += 1
                continue

            print("You:", user_text)

            # STEP 6: Add user message
            conversation.add_user_message(user_text)

            # STEP 7: Generate LLM response
            result = generate_ollama_response(
                conversation.get_history()
            )

            assistant_reply = result["reply"]

            # STEP 8: Save assistant response in conversation
            conversation.add_assistant_response(assistant_reply)

            print("Assistant:", assistant_reply)

            # STEP 9: Generate speech output
            response_dir = out_dir / "responses"
            response_dir.mkdir(parents=True, exist_ok=True)

            output_path = response_dir / f"response_{turn_count:03d}.wav"

            generated_audio_path = generate_speech(
                tts_pipeline,
                assistant_reply,
                output_path
            )

            print("Audio saved:", generated_audio_path)

            # STEP 10: Increment turn counter
            turn_count += 1

        except KeyboardInterrupt:
            print("\nVoice assistant stopped.")
            break

        except Exception as error:
            print(f"Error during this turn: {error}")
            turn_count += 1


if __name__ == "__main__":
    main()
