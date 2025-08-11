import json
import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

# genai.configure(api_key=os.environ["GEMINI_API_KEY"])
genai.configure(api_key='AIzaSyBeiVyAaOV19dyzmHEMI0dpsAtFJ_42qAg')
model = genai.GenerativeModel('gemini-1.5-flash')


def parse_script(script_path="script.json"):
    """
    Parses the JSON script file and returns its content.

    Args:
        script_path (str): The path to the JSON script file.

    Returns:
        dict: The content of the JSON script as a dictionary.
    """
    with open(script_path, 'r') as f:
        script = json.load(f)
        # new_script = script.copy()
        # for i in script['dialogue']:
        return script


def get_script(prompt, script_path="script.json"):
    """
    Generates a script using the Gemini API based on the provided prompt,
    saves it to a file, and returns the parsed script.

    Args:
        prompt (str): The prompt to send to the Gemini API.
        script_path (str): The path to save the generated script file.

    Returns:
        dict: The content of the generated JSON script as a dictionary.
    """
    response = model.generate_content(prompt)
    
    # Extract the JSON string from the response text
    # The response might be wrapped in ```json ... ```
    json_str = response.text.strip()
    if json_str.startswith("```json"):
        json_str = json_str[7:]
    if json_str.endswith("```"):
        json_str = json_str[:-3]
        
    # Parse the JSON string
    try:
        script_data = json.loads(json_str)
    except json.JSONDecodeError as e:
        print(f"Error decoding JSON: {e}")
        print(f"Received text: {json_str}")
        return None

    # Save the script to the specified file
    with open(script_path, 'w') as f:
        json.dump(script_data, f, indent=2)
        
    return script_data



if __name__ == "__main__":
    prompt = '''    
    Generate a humorous and satirical podcast debate between two famous public figures. In this case, the personalities are Donald Trump and Barack Obama. The topic of debate is:
"Should Minecraft or Roblox be the official national sport?"
Donald Trump strongly supports Roblox, while Barack Obama supports Minecraft.
Make the script authentic and funny, keeping each character’s speaking style, personality quirks, and political mannerisms intact. Add subtle and witty political references—e.g., Trump suggesting “building a giant wall in Roblox to keep Mexican players out,” or Obama making references to “healthcare for creepers in Minecraft.”
The script should be in JSON format with the following structure:

{
  "video": "video/background.mp4",
  "title": "My Podcast",
  "characters": [
    {
      "name": "donaldtrump",
      "actions_path": "actions/donaldtrump"
    },
    {
      "name": "barackobama",
      "actions_path": "actions/barackobama"
    }
  ],
  "dialogue": [
    {
      "character": "donaldtrump",
      "action": "confident_smile",
      "text": "Opening line here"
    },
    {
      "character": "barackobama",
      "action": "thoughtful_nod",
      "text": "Response here"
    }
  ]
}
Requirements:

Make the banter witty, with comedic timing.

Give each character at least 6–8 lines.

Keep the JSON properly formatted and ready to use in a script-driven animation or AI video generator.

Include character-specific actions in action fields that fit their personality (e.g., “finger_point”, “laugh_smug”, “facepalm”).

The humor should be satirical but not excessively offensive.
    '''
    script = get_script(prompt)
    print(script)