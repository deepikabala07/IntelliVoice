from assistant.speech_to_text import listen
from assistant.text_to_speech import speak
from assistant.nlp_engine import process_command

def main():
    speak("Hello, I am IntelliVoice. How can I help you?")
    
    while True:
        command = listen()
        if command:
            response = process_command(command)
            speak(response)

if __name__ == "__main__":
    main()
