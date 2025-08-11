from moviepy.editor import VideoFileClip
from PIL import Image
import os

def load_background_video(video_path):
    """
    Loads the background video from the given path.

    Args:
        video_path (str): The path to the video file.

    Returns:
        moviepy.editor.VideoFileClip: The loaded video clip.
    """
    return VideoFileClip(video_path)

def load_character_action(actions_path, action):
    """
    Loads a character's action image.

    Args:
        actions_path (str): The path to the character's actions folder.
        action (str): The name of the action (e.g., "shout").

    Returns:
        PIL.Image.Image: The loaded image.
    """
    image_path = os.path.join(actions_path, f"{action}.png")
    return Image.open(image_path)

if __name__ == '__main__':
    # This is an example and will fail without the assets.
    # from script_parser import parse_script
    # script = parse_script()
    # bg_video = load_background_video(os.path.join('video', script['video']))
    # for char in script['characters']:
    #     for act in script['dialogue']:
    #         if act['character'] == char['name']:
    #             # This assumes you have donaldtrump@shout.png and modi@grimface.png
    #             action_image = load_character_action(char['actions_path'], act['action'])
    #             action_image.show()

    pass