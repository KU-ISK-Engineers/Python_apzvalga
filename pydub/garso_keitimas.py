import random

from pydub import AudioSegment

song = AudioSegment.from_file("Chase The Sun - Bel Tempo.mp3")

# Iškirpti pirmas 10 sekundžių (10 * 1000ms)
song = song[:10000]

processed_song = AudioSegment.empty()
for i in range(0, len(song), 1000):
    db = random.randint(-5, 5)
    fragmentas = song[i:i+1000] + db

    processed_song += fragmentas

processed_song = processed_song.fade_in(2000).fade_out(2000)

processed_song.export("song.mp3", format="mp3")
