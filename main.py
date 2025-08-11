import sys
print(sys.path)
from src.script_parser import parse_script, get_script
from src.tts_generator import generate_audio
from src.video_generation2 import VideoGenerator


def main():
    """
    Main function to generate the podcast video.
    """

    new_prompt = '''
    Generate a humorous and satirical podcast debate between donaldtrump and barackobama.
Randomly assign them a ridiculous but debatable topic, such as:

"Trump VS Obama on Minecraft VS Fortnite."

"Should we replace national anthems with TikTok dance challenges?"

"Is Elon Musk an alien?"

"CSGO is way better than Valorant"

Or any other absurd, unexpected idea, around gaming, politics, coding, on any topic.

The debate should:

Keep each character’s speaking style, personality quirks, and mannerisms intact.

Include satirical political or pop culture references based on who they are.

Use quick comedic timing, occasional playful jabs, and exaggerated opinions.

Output the script in JSON format with the following structure:

{
  "video": "video/background.mp4",
  "title": "My Podcast",
  "characters": [
    {
      "name": "character1",
      "actions_path": "actions/character1"
    },
    {
      "name": "character2",
      "actions_path": "actions/character2"
    }
  ],
  "dialogue": [
    {
      "character": "character1",
      "action": "first_action_here",
      "text": "Opening line here"
    },
    {
      "character": "character2",
      "action": "second_action_here",
      "text": "Response here"
    }
  ]
}
Requirements:

Always choose new famous personalities and a fresh absurd debate topic each time.

Give each character 2 - 3 lines but add more if the line are funny and interesting.

The whole script should contain atleast 30 - 50 lines

Strictly Use only these actions in "action" fields that match their personalities or the current sentence's context (e.g. angry, crying, excited, eye_roll, happy, laugh, mad, no, normal, sad, smile, surprise, taunt).
if no suitable action is found, use normal.

The humor should be witty, satirical, and over-the-top, but not excessively offensive.
    '''

    prompt = '''
    Generate a humorous, satirical, and over-the-top podcast debate between donaldtrump and barackobama.
assign them a ridiculous but debatable topic, such as:
the current topic is 

"Is CSGO better than Valorant"

Rules for writing:

Give each character 8–12 lines of dialogue.

Each line must be 2–3 sentences long, filled with their personality quirks, jabs at each other, callbacks, and exaggerated reasoning.

Escalate the argument as it goes — start mildly funny, get increasingly ridiculous.

Include character-specific mannerisms in their speech style (e.g., Trump’s self-praise & insults, Obama’s calm but sly comebacks, etc.).

End with a final punchline or absurd “agreement”.

Output in JSON format with this structure:

{
  "video": "video/background.mp4",
  "title": "My Podcast",
  "characters": [
    {
      "name": "character1",
      "actions_path": "actions/character1"
    },
    {
      "name": "character2",
      "actions_path": "actions/character2"
    }
  ],
  "dialogue": [
    {
      "character": "character1",
      "action": "first_action_here",
      "text": "Opening line here"
    },
    {
      "character": "character2",
      "action": "second_action_here",
      "text": "Response here"
    }
  ]
}
Additional requirements:

Strictly Use only these actions in "action" fields that match their personalities or the current sentence's context (e.g. angry, crying, excited, eye_roll, happy, laugh, mad, no, normal, sad, smile, surprise, taunt).
if no suitable action is found, use normal.

The humor should feel improvised, unpredictable, and engaging enough to last 60–90 seconds when read aloud.
    '''

    print("Parsing script...")
    # script = get_script(prompt)
    script = parse_script("script.json")

    project_name = script['title']

    print("Generating audio...")
    audio_files = generate_audio(script['dialogue'], project_name)

    print("Creating video...")
    video_generation = VideoGenerator()
    video_generation.generate_video(script)

    print("Video generation complete! Check out output.mp4")

if __name__ == '__main__':
    main()
