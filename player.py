# player.py
import os
import random
import vlc
from config import SUPPORTED_FORMATS

class MediaPlayer:
    def __init__(self, video_frame=None, volume=70):
        self.instance = vlc.Instance()
        self.player = self.instance.media_player_new()
        self.current_media = None
        self.loop_enabled = False
        self.shuffle_enabled = False
        self.queue = []
        self.video_frame = video_frame
        self.player.audio_set_volume(volume)

    def load_file(self, path):
        if not os.path.exists(path):
            raise FileNotFoundError(path)

        media = self.instance.media_new(path)
        self.player.set_media(media)

        # Attach video to Tkinter frame if provided
        if self.video_frame and path.lower().endswith((".mp4", ".avi", ".mkv")):
            if os.name == "nt":
                self.player.set_hwnd(self.video_frame.winfo_id())
            else:
                self.player.set_xwindow(self.video_frame.winfo_id())

        self.current_media = path

    def play(self, path=None):
        if path:
            self.load_file(path)
        self.player.play()

    def pause(self): self.player.pause()
    def resume(self): self.player.play()
    def stop(self): self.player.stop()
    def set_volume(self, value): self.player.audio_set_volume(int(value))

    def seek(self, seconds):
        length = self.player.get_length() / 1000
        pos = self.player.get_time() / 1000
        new_time = max(0, min(pos + seconds, length))
        self.player.set_time(int(new_time * 1000))

    def toggle_loop(self): self.loop_enabled = not self.loop_enabled
    def toggle_shuffle(self): self.shuffle_enabled = not self.shuffle_enabled

    def add_to_queue(self, path): self.queue.append(path)
    def next_in_queue(self):
        if self.loop_enabled and self.current_media:
            return self.current_media
        elif self.shuffle_enabled and self.queue:
            return random.choice(self.queue)
        elif self.queue:
            return self.queue.pop(0)
        return None
    def play_next(self):
        next_media = self.next_in_queue()
        if next_media:
            self.play(next_media)
        else:
            print("No more media in queue.")
    def clear_queue(self): self.queue.clear()
    def remove_from_queue(self, path):
        if path in self.queue:
            self.queue.remove(path)
        else:
            print(f"{path} not found in queue.")
    def get_queue(self):
        return self.queue
    def is_playing(self):
        return self.player.is_playing()
    def is_paused(self):
        return self.player.get_state() == vlc.State.PAUSED
    def is_stopped(self):
        return self.player.get_state() == vlc.State.STOPPED
    def get_current_time(self):
        return self.player.get_time() / 1000
    def get_duration(self):
        return self.player.get_length() / 1000
    def get_volume(self):
        return self.player.audio_get_volume()
    def get_current_media(self):
        return self.current_media
    def get_state(self):
        return self.player.get_state()
    def get_position(self):
        return self.player.get_position()
    def set_position(self, position):
        self.player.set_position(position)