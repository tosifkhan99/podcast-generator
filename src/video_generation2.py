import json
import os
from moviepy import (
    VideoFileClip, AudioFileClip, ImageClip, CompositeVideoClip, 
    concatenate_videoclips, TextClip, CompositeAudioClip
)
from moviepy.video.fx.Crop import Crop
from moviepy.video.fx.Resize import Resize
from pathlib import Path
from src.utils.name_normalizer import name_normalize

class VideoGenerator:
    def __init__(self, config=None):
        """Initialize video generator with configuration options"""
        self.config = self._load_default_config()
        if config:
            self.config.update(config)
    
    def _load_default_config(self):
        """Default configuration with all available options"""
        return {
            # Video settings
            "output_resolution": (1080, 1920),
            "fps": 60,
            
            # Character display settings
            "layout_style": "simple",  # Options: "side_by_side", "split_screen", "overlay", "simple"
            "character_size": (750, 750),  # Target size for character images
            "maintain_aspect_ratio": True,
            "character_margin": 300,  # Margin from edges
            
            # GIF settings
            "use_gifs": True,  # NEW: Enable GIF support
            "gif_loop": True,  # NEW: Whether to loop GIFs
            "gif_speed_multiplier": 1.0,  # NEW: Speed up/slow down GIFs (1.0 = normal speed)
            
            # Speaking indication
            "speaking_scale": 1.15,  # How much to scale speaking character
            "non_speaking_opacity": 0.7,  # Opacity of non-speaking character
            
            # Text/Subtitle settings
            "show_subtitles": True,
            "subtitle_fontsize": 54,
            "subtitle_color": "white",
            "subtitle_position": "bottom",  # "bottom", "top", "center"
            "subtitle_margin": 200,
            
            # Dramatic effects based on actions
            "enable_dramatic_effects": True,
            "effect_intensity": 0.8,  # 0.0 to 1.0
            
            # Background settings
            "background_dim": 0.3,  # 0.0 to 1.0, how much to dim background
            
            # Output settings
            "output_path": "output.mp4",
            "quality": "medium"  # "low", "medium", "high"
        }
    
    # def _get_dramatic_effect(self, action_name):
    #     """Map action names to dramatic effects"""
    #     effect_map = {
    #         # Aggressive/Intense actions
    #         "angry": {"zoom": 1.2, "fade": 0.9},
    #         "mad": {"zoom": 1.3, "fade": 0.9},
    #         "furious": {"zoom": 1.4, "fade": 0.8},
    #         "ugly": {"zoom": 1.1, "fade": 0.9},
            
    #         # Happy/Positive actions
    #         "happy": {"zoom": 1.1, "fade": 1.0},
    #         "excited": {"zoom": 1.2, "fade": 1.0},
    #         "laugh": {"zoom": 1.15, "fade": 1.0},
            
    #         # Sad/Negative actions
    #         "sad": {"zoom": 0.9, "fade": 0.6},
    #         "crying": {"zoom": 0.95, "fade": 0.5},
    #         "disappointed": {"zoom": 0.95, "fade": 0.7},
            
    #         # Surprised/Shocked actions
    #         "surprised": {"zoom": 1.3, "fade": 1.0},
    #         "shocked": {"zoom": 1.4, "fade": 1.0},
    #         "confused": {"zoom": 1.1, "fade": 0.8},
            
    #         # Neutral/Calm actions
    #         "normal": {"zoom": 1.0, "fade": 1.0},

    #         # Meme-specific actions
    #         "grimface": {"zoom": 1.2, "fade": 0.9},
    #         "facepalm": {"zoom": 1.0, "fade": 0.8},
    #         "smirk": {"zoom": 1.1, "fade": 1.0},
    #     }
        
    #     return effect_map.get(action_name.lower(), {"zoom": 1.0, "fade": 1.0})
    
    # def _apply_dramatic_effects(self, clip, action_name):
    #     """Apply dramatic effects to a character clip based on action"""
    #     if not self.config["enable_dramatic_effects"]:
    #         return clip
            
    #     effects = self._get_dramatic_effect(action_name)
    #     intensity = self.config["effect_intensity"]
        
    #     # Apply zoom effect
    #     if "zoom" in effects and effects["zoom"] != 1.0:
    #         zoom_factor = 1 + (effects["zoom"] - 1) * intensity
    #         clip = Resize(zoom_factor).apply(clip)
        
    #     # Apply fade effect
    #     if "fade" in effects and effects["fade"] != 1.0:
    #         fade_amount = effects["fade"] * intensity + (1 - intensity)
    #         clip = clip.with_opacity(fade_amount)
        
    #     return clip
    
    def _load_character_media(self, character_data, duration):
        """Load character media (GIF or image) and return a clip"""
        # Try different file extensions in order of preference
        extensions = [".png", ".jpg", ".gif", ".jpeg"]
        
        img_path = None
        for ext in extensions:
            potential_path = os.path.join(character_data['actions_path'], f"{name_normalize(character_data['action'])}{ext}")
            print("potential path" , potential_path)
            if Path(potential_path).exists():
                img_path = potential_path
                break
        
        # Fallback to normal action if specific action not found
        if not img_path:
            for ext in extensions:
                fallback_path = os.path.join(character_data['actions_path'], f"normal{ext}")
                if Path(fallback_path).exists():
                    img_path = fallback_path
                    break
        
        if not img_path:
            raise FileNotFoundError(f"Character media not found for action: {character_data['action']}, path: {img_path}")
        
        # Load the media file
        if img_path.lower().endswith('.gif'):
            # Load as video clip for GIF
            clip = VideoFileClip(img_path, has_mask=True)
            
            # Apply speed multiplier if specified
            if self.config["gif_speed_multiplier"] != 1.0:
                # Change speed by modifying duration
                new_duration = clip.duration / self.config["gif_speed_multiplier"]
                clip = clip.with_duration(new_duration)
            
            # Handle looping for GIFs
            if self.config["gif_loop"] and clip.duration < duration:
                # Calculate how many loops we need
                loops_needed = int(duration / clip.duration) + 1
                clip = concatenate_videoclips([clip] * loops_needed)
            
            # Trim to exact duration needed
            clip = clip.subclipped(0, min(clip.duration, duration))
            
        else:
            # Load as static image
            clip = ImageClip(img_path)
        
        return clip
    
    def _create_character_clip(self, character_data, audio_clip, is_speaking=True, character_index=0, total_characters=2):
        """Create a character clip with positioning and effects"""
        # Load character media (GIF or image)
        clip = self._load_character_media(character_data, audio_clip.duration)
        
        # Resize character media
        target_w, target_h = self.config["character_size"]
        
        if self.config["maintain_aspect_ratio"]:
            # Resize maintaining aspect ratio
            clip_w, clip_h = clip.size
            scale = min(target_w / clip_w, target_h / clip_h)
            new_w, new_h = int(clip_w * scale), int(clip_h * scale)
            clip = Resize((new_w, new_h)).apply(clip)
        else:
            clip = Resize((target_w, target_h)).apply(clip)
        
        # Apply dramatic effects based on action
        # clip = self._apply_dramatic_effects(clip, character_data['action'])
        
        # Position character based on layout style
        clip = self._position_character(clip, character_index, total_characters, is_speaking)
        
        # Apply speaking effects
        if is_speaking:
            scale_factor = self.config["speaking_scale"]
            clip = Resize(scale_factor).apply(clip)
        else:
            opacity = self.config["non_speaking_opacity"]
            clip = clip.with_opacity(opacity)
        
        return clip.with_duration(audio_clip.duration)
    
    def _position_character(self, clip, character_index, total_characters, is_speaking):
        """Position character based on layout style"""
        video_w, video_h = self.config["output_resolution"]
        margin = self.config["character_margin"]
        
        if self.config["layout_style"] == "side_by_side":
            if character_index == 0:  # First character (left)
                position = (margin, video_h * 0.4)
            else:  # Second character (right)
                position = (video_w - clip.size[0] - margin, video_h * 0.4)
                
        elif self.config["layout_style"] == "split_screen":
            if character_index == 0:  # Left half
                position = (video_w // 4 - clip.size[0] // 2, video_h * 0.4)
            else:  # Right half
                position = (3 * video_w // 4 - clip.size[0] // 2, video_h * 0.4)
                
        elif self.config["layout_style"] == "overlay":
            # Stack vertically with speaking character on top
            if is_speaking:
                position = ("center", video_h * 0.3)
            else:
                position = ("center", video_h * 0.6)
        elif self.config["layout_style"] == "simple":
            # Only speaking character appears at bottom center
            position = ("center", video_h - clip.size[1] - margin)
        else:
            position = ("center", "center")
        
        return clip.with_position(position)
    
    def _create_subtitle_clip(self, text, duration):
        """Create subtitle clip with styling"""
        if not self.config["show_subtitles"]:
            return None
            
        video_w, video_h = self.config["output_resolution"]
        
        # Create text clip with compatible parameters
        try:
            txt_clip = TextClip(
                text=text,
                font_size=self.config["subtitle_fontsize"],
                color=self.config["subtitle_color"],
                method='caption',
                size=(video_w - 100, None)
            )
        except Exception as e:
            # Fallback: minimal parameters
            txt_clip = TextClip(
                text=text,
                fontsize=self.config["subtitle_fontsize"],
                color=self.config["subtitle_color"]
            )
        
        # Position subtitle
        if self.config["subtitle_position"] == "bottom":
            position = ("center", video_h - self.config["subtitle_margin"])
        elif self.config["subtitle_position"] == "top":
            position = ("center", self.config["subtitle_margin"])
        else:  # center
            position = ("center", "center")
        
        return txt_clip.with_position(position).with_duration(duration)
    
    def _prepare_background_video(self, bg_video_path, total_duration):
        """Prepare and process background video"""
        bg = VideoFileClip(bg_video_path)
        
        # Crop and resize to target resolution
        ow, oh = bg.size
        target_w, target_h = self.config['output_resolution']
        
        # Center crop to vertical format
        aspect_target = target_w / target_h
        aspect_bg = ow / oh
        
        if aspect_bg > aspect_target:  # too wide, crop width
            new_w = int(aspect_target * oh)
            x1 = (ow - new_w) // 2
            crop = Crop(x1=x1, y1=0, x2=x1 + new_w, y2=oh)
            bg = crop.apply(bg)
        elif aspect_bg < aspect_target:  # too tall, crop height
            new_h = int(ow / aspect_target)
            y1 = (oh - new_h) // 2
            crop = Crop(x1=0, y1=y1, x2=ow, y2=y1 + new_h)
            bg = crop.apply(bg)
        
        # Resize to exact dimensions
        resize = Resize(self.config['output_resolution'])
        bg = resize.apply(bg)
        
        # Loop background if shorter than needed
        if bg.duration < total_duration:
            loop_count = int(total_duration / bg.duration) + 1
            bg = concatenate_videoclips([bg] * loop_count)
        
        # Trim to exact duration
        bg = bg.subclipped(0, total_duration)
        
        # Apply background effects
        bg = bg.without_audio()  # Remove original audio
        
        if self.config["background_dim"] > 0:
            bg = bg.with_opacity(1 - self.config["background_dim"])
            
        return bg
    
    def generate_video(self, script):
        """Main method to generate video from script"""
        print("Starting video generation...")
        
        # Extract script data
        bg_video_path = script['video']

        if not Path(bg_video_path).exists():
            # raise FileNotFoundError(f"Background video file not found: {bg_video_path}")
            bg_video_path = "video/background.mp4"

        title = script['title']
        characters_info = {c['name']: c['actions_path'] for c in script['characters']}
        dialogue = script['dialogue']
        
        # Load all audio clips and calculate total duration
        print("Loading audio clips...")
        audio_clips_loaded = []
        total_duration = 0
        
        for i, line in enumerate(dialogue):
            audio_path = f"audio/{title}/{name_normalize(line['character'])}_{i}.wav"
            if not Path(audio_path).exists():
                raise FileNotFoundError(f"Audio file not found: {audio_path}")
            
            audio = AudioFileClip(audio_path)
            audio_clips_loaded.append(audio)
            total_duration += audio.duration
        
        print(f"Total video duration: {total_duration:.2f} seconds")
        
        # Prepare background video
        print("Preparing background video...")
        bg_video = self._prepare_background_video(bg_video_path, total_duration)
        
        # Create dialogue clips
        print("Creating dialogue clips...")
        video_clips = [bg_video]  # Start with background
        audio_clips_for_composite = []  # Collect audio clips separately
        current_time = 0
        
        # Get unique characters for positioning
        unique_characters = list(set(line['character'] for line in dialogue))
        character_positions = {char: i for i, char in enumerate(unique_characters)}
        
        for i, line in enumerate(dialogue):
            character = line['character']
            action = line['action']
            text = line['text']
            audio = audio_clips_loaded[i]
            
            # Create character data
            character_data = {
                'actions_path': characters_info[character],
                'action': action
            }
            
            # Create clips for all characters in this dialogue segment
            for char_name in unique_characters:
                is_speaking = (char_name == character)
                char_index = character_positions[char_name]
                
                # For "simple" layout, only create clip for speaking character
                if self.config["layout_style"] == "simple" and not is_speaking:
                    continue
                
                if is_speaking:
                    # Speaking character uses current action
                    char_data = character_data
                else:
                    # Non-speaking character uses neutral/idle action
                    char_data = {
                        'actions_path': characters_info[name_normalize(char_name)],
                        'action': 'normal'  # Fallback to normal pose
                    }
                
                char_clip = self._create_character_clip(
                    char_data, audio, is_speaking, char_index, len(unique_characters)
                )
                char_clip = char_clip.with_start(current_time)
                video_clips.append(char_clip)
            
            # Add subtitle if enabled
            subtitle_clip = self._create_subtitle_clip(text, audio.duration)
            if subtitle_clip:
                subtitle_clip = subtitle_clip.with_start(current_time)
                video_clips.append(subtitle_clip)
            
            # Collect audio separately for final composition
            audio_clip = audio.with_start(current_time)
            audio_clips_for_composite.append(audio_clip)
            
            current_time += audio.duration
        
        print("Compositing final video...")
        # Create final composite with only video clips
        final_video = CompositeVideoClip(video_clips, size=self.config['output_resolution'])
        
        # Add combined audio to the final video
        if audio_clips_for_composite:
            try:
                combined_audio = CompositeAudioClip(audio_clips_for_composite)
                final_video = final_video.with_audio(combined_audio)
            except Exception as e:
                print(f"Warning: Could not composite audio properly: {e}")
                print("Proceeding without audio...")
        
        # Set quality parameters
        quality_settings = {
            "low": {"bitrate": "1000k", "audio_bitrate": "128k"},
            "medium": {"bitrate": "2000k", "audio_bitrate": "192k"},
            "high": {"bitrate": "3000k", "audio_bitrate": "256k"}
        }
        
        settings = quality_settings[self.config["quality"]]
        
        print(f"Writing video to {self.config['output_path']}...")
        try:
            # Try with standard settings first
            final_video.write_videofile(
                self.config['output_path'],
                fps=self.config["fps"],
                bitrate=settings["bitrate"],
                audio_bitrate=settings["audio_bitrate"]
            )
        except Exception as e:
            print(f"First attempt failed: {e}")
            print("Trying without audio bitrate...")
            try:
                final_video.write_videofile(
                    self.config['output_path'],
                    fps=self.config["fps"],
                    bitrate=settings["bitrate"]
                )
            except Exception as e2:
                print(f"Second attempt failed: {e2}")
                print("Trying with minimal settings...")
                try:
                    final_video.write_videofile(
                        self.config['output_path'],
                        fps=15
                    )
                except Exception as e3:
                    print(f"Final attempt failed: {e3}")
                    # Last resort: basic parameters only
                    final_video.write_videofile(self.config['output_path'])
        
        print("Video generation complete!")
        return final_video


# Example usage with GIF configuration
if __name__ == "__main__":
    # Configure for simple layout with GIFs
    simple_config = {
        "use_gifs": True,
        "gif_loop": True,
        "gif_speed_multiplier": 1.2,
        "layout_style": "simple",  # NEW: Only speaking character appears
        "enable_dramatic_effects": True,
        "output_path": "simple_meme_podcast.mp4",
        "character_size": (300, 300),  # Slightly smaller for bottom placement
        "character_margin": 80  # More margin from bottom edge
    }
    
    generator = VideoGenerator(simple_config)
    
    # Your script would work the same way, but now it will look for .gif files first
    script = {
        "video": "video/minecraft_roblox_debate.mp4",
        "title": "The Great National Sport Debate: Minecraft vs. Roblox",
        "characters": [
            {
                "name": "donaldtrump",
                "actions_path": "actions/donaldtrump"  # Should contain .gif files now
            },
            {
                "name": "barackobama", 
                "actions_path": "actions/barackobama"  # Should contain .gif files now
            }
        ],
        "dialogue": [
            {
                "character": "donaldtrump",
                "action": "confident_smile",  # Will look for confident_smile.gif first
                "text": "Folks, let me tell you, Roblox is HUGE. The best. The most tremendous game. Believe me."
            }
            # ... rest of dialogue
        ]
    }
    
    # generator.generate_video(script)