from pydub import AudioSegment

song = AudioSegment.from_file("Chase The Sun - Bel Tempo.mp3")

# Iškirpti pirmas 10 sekundžių (10 * 1000ms)
first_10_seconds = song[:10000]

# Sujungti du gabalus (kaip sudėti stringus!)
combined = first_10_seconds + song[-5000:] # Pradžia + paskutinės 5 sek.

combined.export("combined.mp3", format="mp3")