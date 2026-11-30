from gtts import gTTS

def text_to_speech(text):
    tts = gTTS(text)
    filename = "translated.mp3"
    tts.save(filename)
    return filename