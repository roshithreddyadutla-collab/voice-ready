# voice-ready

Convert audio to mono 16 kHz WAV for speech recognition.

Requires Python 3.9+ and FFmpeg on your PATH. No pip packages needed.

~~~sh
python voice_ready.py input.mp4 speech.wav
~~~

Choose a new output filename. Existing files are preserved.
The input must contain the required media track. Processing happens locally.

Released under the Zero-Clause BSD license.
