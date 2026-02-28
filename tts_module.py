import pyttsx3

def text_to_speech(text, output_file="output_audio.mp3"):
    engine = pyttsx3.init()
    engine.save_to_file(text, output_file)
    engine.runAndWait()
    return {"status": "success", "file": output_file}