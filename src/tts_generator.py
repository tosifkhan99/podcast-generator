import os
import time

from src.utils.name_normalizer import name_normalize
from src.chatterbox.main import Generator

def generate_audio(dialogue, project_name, audio_dir="audio"):
    """
    Generates audio files for each line of dialogue.

    Args:
        dialogue (list): A list of dialogue dictionaries from the script.
        project_name (str): The name of the project.
        audio_dir (str): The directory to save the audio files in.

    Returns:
        A list of paths to the generated audio files.
    """

    output_path = os.path.join(audio_dir, project_name)

    if not os.path.exists(output_path):
        os.makedirs(output_path)

    start_time = time.time()
    audio_files = []
    generator = Generator()
    for i, line in enumerate(dialogue):
        character = line['character']
        text_to_speak = line['text']
        output_filename = os.path.join(output_path, f"{name_normalize(character)}_{i}.wav")
        print(f"Attempting to generate audio file: {output_filename}")
        generator.generate_audio(text=text_to_speak, audio_prompt_path=os.path.join("audio", "audio-sample", f"{name_normalize(character)}.mp3"), output_path=output_filename)

        # Check if the file was created
        if os.path.exists(output_filename):
            print(f"  [SUCCESS] File created at: {output_filename}")
            audio_files.append(os.path.abspath(output_filename))
        else:
            print(f"  [FAILURE] File not found after generation: {output_filename}")

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Time taken to generate audio files: {elapsed_time:.2f} seconds")

    return audio_files

if __name__ == '__main__':
    # This is an example and will fail without the library and script.
    # from script_parser import parse_script
    # script = parse_script()
    # generate_audio(script['dialogue'])
    pass
