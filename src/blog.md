# How I Wrote an AI Meme Debate generator without burning a hole in my pocket.

## The Motivation.
Sunday noon, Doing doomscroll, And then i saw a bunch of fictional charcters explaing a tech term on a social media post, and one though that immediately crossed my is how they managed to produce this, at first it can be done via preparing the resources and some video editing, but i wanted to automate this stuff, this was an intresting and a quick bite to take(not really, early condifdence(some emoji)) so I decided to write a script that would generate a meme debate for me.

## The Problem
Automate the process of 
* get the content script -> get the character assets (images/gifs) -> gett the character's audio's(this is pretty intresting and simple as well) -> stich everything together into a video -> You got a meme podcast.


although it could be any kind of digital debate or conversation depiction, it all boils down to what script you are using the assets(images/audio) and you can generate kind of any conversation.

## Solution or TLDR;
1. Get the script from an LLM
2. Use a TTS model or as a service provider(elevenlabs) to convert text to audio.
3. Use the python's MoviePy library to stich images and generated audio files together.

## Getting the ingredients of the MEME.
### The script
This can be done via multiple ways, but two of the methods can shine the most its either manual writing or getting someone to write it for you, but since the goal is to automate the process, i can give this work to an LLM, all i need to do is some prompting and we got our script. but before processing this script, it should be into some format that our script expects, so this is what i defined

{
  "video": "video/debate_background.mp4", # The background video
  "title": "Trump vs. Obama: Is Bigfoot a Deep State Operative?", # The title of the video, could be anything
  "characters": [ # the characters that are taking part in the video
    {
      "name": "Donald Trump",
      "actions_path": "actions/donaldtrump" # Actions are the images that are used to represent the character's actions
    },
    {
      "name": "Barack Obama",
      "actions_path": "actions/barackobama"
    }
  ],
  "dialogue": [
    {
      "character": "Donald Trump", # the character that is speaking
      "action": "taunt", # The name of the action image
      "text": "Folks, let me tell you, Bigfoot?  Fake news!  Total hoax!  Believe me.  The Deep State, they're behind it.  Probably colluding with the failing New York Times and Crooked Hillary!" # The line for that character
    },
    {
      "character": "Barack Obama",
      "action": "smile",
      "text": "Now, Donald, while I agree that the Deep State is\u2026 complicated,  I think we can all agree that attributing Bigfoot's existence to a vast political conspiracy is, shall we say, a bit of a stretch."
    } 
    ... and this goes on and on.
  ]
}

### Getting the audio files for the video.
Its quite easy to generate the audio from text, there are many libraries in python that can do that, gTTS is one of the example, but this will produce a bland robotic audio that is just reading the given text, and there is no feelings or emotion associated with it

But In order the get the best audios, which represents emotion, sarcasm, and satire with some accent, there are many other options, such as elevenlabs, it allows you to clone and generate voices, but that too is within the paid plan, And I Mentioned I DID THAT FOR FREE, so now here is the superhero of our story, which is fast, runs locally in your potato system, (add some sarcasm here) and generate pretty great results. The library is ChatterBox.

Although i spent couple of hours on huggingface tried to understand different models and yes are many others which might do the job better, but for the time being i picked the best and fasted solution for me.

code```
import torchaudio as ta
from chatterbox.tts import ChatterboxTTS

model = ChatterboxTTS.from_pretrained(device="cpu") # or "cuda"


text = "Ezreal and Jinx teamed up with Ahri, Yasuo, and Teemo to take down the enemy's Nexus in an epic late-game pentakill."
wav = model.generate(text)
ta.save("test-1.wav", wav, model.sr)

# If you want to synthesize with a different voice, specify the audio prompt
AUDIO_PROMPT_PATH = "YOUR_FILE.wav"
wav = model.generate(text, audio_prompt_path=AUDIO_PROMPT_PATH)
ta.save("test-2.wav", wav, model.sr)
```

Only this much code is enough to generate or clone the voice.


### Getting the images
I had to download them manually, a hard 20 minute run to get everything, didnot wanted to spend another 2 hours for automating this (emoji).


### Writing the script
The most hardest part for me i guess, Video editing is a skill, and writing code to edit that video is whole lot on another level, Here MoviePy helped me into this by a lot, Without this it would be a total nightmare for me


Now everything is ready, just placed them into their respective actions folder and ran the script

## The Result;
The generated content was great, the audios, images and their action was a perfect combo of and serves the purpose of a meme. here is the link to the result.

## Conclusion
<INsert conclusion>