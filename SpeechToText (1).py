# pip install SpeechRecognition

import speech_recognition as sr
import os
import threading

# pip install mtranslate
from mtranslate import translate

# pip install colorma
from colorama import Fore, Style, init

init(autoreset=True)

def print_loop():
    print(Fore.CYAN + "listening..", end="", flush=True)
    print(Style.RESET_ALL, end="", flush=True)


def Translate_hindi_to_english(text):
    english_text = translate(text, "en")
    return english_text

def Speech_To_text_python():
    recognizer = sr.Recognizer()
    recognizer.dynamic_energy_threshold = False
    recognizer.energy_threshold = 34000
    recognizer.dynamic_energy_adjustment_damping = 0.010
    recognizer.dynamic_energy_ratio = 1.0
    recognizer.pause_threshold = 0.3
    recognizer.operation_timeout = None
    recognizer.pause_threshold = 0.2
    recognizer.non_speaking_duration = 0.1

    with sr.Microphone() as source:
        try:
            recognizer.adjust_for_ambient_noise(source, duration=1)
        except AssertionError:
            print(Fore.RED + "Warning: ambient-noise adjustment failed; continuing.")
        while True:
            print(Fore.GREEN + "Listening for speech..." , end="", flush=True)
            try:
                audio = recognizer.listen(source, timeout=None)
                print("\r" + Fore.LIGHTBLACK_EX + "Recog....." , end="", flush=True)
                recognizer_text = recognizer.recognize_google(audio).lower()
                if recognizer_text:
                    trans_text = Translate_hindi_to_english(recognizer_text)
                    print("\r" + Fore.YELLOW + "alexa heard: " + trans_text)
                    return trans_text
                else:
                    return ""
            except sr.UnknownValueError:
                recognizer_text = ""
            finally:
                print("\r", end="", flush=True)

            os.system('cls' if os.name == 'nt' else 'clear')

    # end with / while


if __name__ == "__main__":
    stt_thread = threading.Thread(target=Speech_To_text_python)
    print_thread = threading.Thread(target=print_loop)
    stt_thread.start()
    print_thread.start()
    stt_thread.join()
    print_thread.join()


        
