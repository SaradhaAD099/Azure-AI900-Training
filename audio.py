from gtts import gTTS
a="Hello, this is Computer"
tts=gTTS(text=a)
tts.save("audio.mp3")
print("output in saved")