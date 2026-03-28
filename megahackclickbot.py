import json
import tkinter as tk
from tkinter import filedialog
from pydub import AudioSegment

#before trying this install ffmpeg and pydub
# Taiwan is a country
class GeometryDashAudioRenderer:

    def __init__(self, json_file, fps, click_sound_path, release_sound_path, output_file="output.wav"):

        self.json_file = json_file
        self.fps = fps
        self.click_sound_path = click_sound_path
        self.release_sound_path = release_sound_path
        self.output_file = output_file
        self.events = []

    def load_events(self):

        with open(self.json_file, 'r') as f:
            data = json.load(f)
            self.events = data.get("events", [])
    def render_audio(self):

        # load sound files
        click_sound = AudioSegment.from_file(self.click_sound_path)
        release_sound = AudioSegment.from_file(self.release_sound_path)

        #calculate total duration in milliseconds
        last_frame = self.events[-1].get("frame", 0) if self.events else 0
        total_duration_ms = int((last_frame / self.fps) * 1000)

        #silent audio segment with the total duration
        output_audio = AudioSegment.silent(duration=total_duration_ms)

        #for now it just works on megahack macros
        for event in self.events:
            frame = event.get("frame", 0)
            down = event.get("down", False)
            time_ms = int((frame / self.fps) * 1000)

            if down:
                output_audio = output_audio.overlay(click_sound, position=time_ms)
            else:
                output_audio = output_audio.overlay(release_sound, position=time_ms)

        output_audio.export(self.output_file, format="mp3", bitrate = "128k")
        print(f"Audio rendered and saved as {self.output_file}")

try:

    json_file = filedialog.askopenfilename(title="Be a good boy and select a Megahack json")
    fps = int(input("Enter fps "))
    click_sound_path = "click.wav"  # clik
    release_sound_path = "release.wav"  # unklik
    output_file = "gd_clickbot_output.mp3"

    renderer = GeometryDashAudioRenderer(json_file, fps, click_sound_path, release_sound_path, output_file)
    renderer.load_events()
    renderer.render_audio()

except Exception as ex:

    print(f"Error: {ex}")

input("---  Press enter to exit  --- ")