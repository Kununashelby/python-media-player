# tests/test_player.py
import pytest
from player import MediaPlayer

def test_queue():
    player = MediaPlayer()
    player.add_to_queue("song1.mp3")
    assert player.next_in_queue() == "song1.mp3"
    player.add_to_queue("song2.mp3")
    assert player.next_in_queue() == "song1.mp3"
    player.play_next()          