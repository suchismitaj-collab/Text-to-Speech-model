from kokoro_onnx import Kokoro
import soundfile as sf

# biography
bio = """
My name is Suchismita Jana. I am pursuing B.Tech in Computer Engineering 
from Somaiya Vidyavihar University. Currently, I am in the second year. 
I have completed my first year with 9.77 CGPA in Semester 1. I am passionate 
about Full Stack Development, Artificial Intelligence and Machine Learning. 
I am willing to explore and gain experience in these fields.

I have thus joined TMRT as an intern. Here, I have worked with many automation 
and machine learning tools. I have gained experience with Python. I have also 
worked on many small tasks and projects. I look forward to contribute to even 
bigger projects and successfully complete them.
"""
kokoro = Kokoro("kokoro-v1.0.onnx", "voices-v1.0.bin")
# Generate audio
samples, sample_rate = kokoro.create(
    bio,
    voice="bf_emma",
    speed=1.0,
    lang="en-gb"
)

# Save the file
sf.write("my_bio.wav", samples, sample_rate)
print("✅ Done! Saved as my_bio.wav")