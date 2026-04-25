import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random
import time

score = 0

duration = 5  # секунды записи
sample_rate = 44100

# Спрашиваем у пользователя уровень сложности (easy/medium/hard)
while True:
    difficult = input('введи сложность: easy, medium, hard.')

    words_by_level = {
        "easy": ["cat", "dog", "apple", "milk", "sun"],
        "medium": ["banana", "school", "friend", "window", "yellow"],
        "hard": ["technology", "", "university", "pronunciation", "imagination"]
    }
    if difficult == 'easy':
        word_easy = random.choice(words_by_level['easy'])
        print("твое слово", word_easy)
        print("Говори...")
        
        recording = sd.rec(
            int(duration * sample_rate), # длительность записи в сэмплах
            samplerate=sample_rate,      # частота дискретизации
            channels=1,                  # 1 — это моно
            dtype="int16")               # формат аудиоданных
        sd.wait()  # ждём завершения записи

        wav.write("output.wav", sample_rate, recording)
        print("Запись завершена, теперь распознаём...")

        recognizer = sr.Recognizer()
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)
            print(audio)

        try:
            text = recognizer.recognize_google(audio, language="en-US")
            
        
            translator = Translator()
            translated = translator.translate(text, dest = 'ru')  # здесь 'en' — это английский
            if word_easy == text:
                print('правильно')
                score += 100
            
            else: 
                print("неправильно")
                score -= 100
        except sr.UnknownValueError:             # - если Google не понял речь (шум, молчание)
            print("Не удалось распознать речь.")
        except sr.RequestError as e:             # - если нет интернета или API недоступен
            print(f"Ошибка сервиса: {e}")
        except Exception as e:
            print(f"Ошибка {e}")
        print(score, "score")

    if difficult == 'medium':
        word_medium = random.choice(words_by_level['medium'])
        print("твое слово", word_medium)
        print("Говори...")
        
        recording = sd.rec(
            int(duration * sample_rate), # длительность записи в сэмплах
            samplerate=sample_rate,      # частота дискретизации
            channels=1,                  # 1 — это моно
            dtype="int16")               # формат аудиоданных
        sd.wait()  # ждём завершения записи

        wav.write("output.wav", sample_rate, recording)
        print("Запись завершена, теперь распознаём...")

        recognizer = sr.Recognizer()
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)
            print(audio)

        try:
            text = recognizer.recognize_google(audio, language="en-US")
            
        
            translator = Translator()
            translated = translator.translate(text, dest = 'ru')  # здесь 'en' — это английский
            if word_medium == text:
                print('правильно')
                score += 150
            else: 
                print("неправильно")
                score -= 150
        except sr.UnknownValueError:             # - если Google не понял речь (шум, молчание)
            print("Не удалось распознать речь.")
        except sr.RequestError as e:             # - если нет интернета или API недоступен
            print(f"Ошибка сервиса: {e}")
        except Exception as e:
            print(f"Ошибка {e}")

        print(score, "score")

    if difficult == 'hard':
        word_hard = random.choice(words_by_level['hard'])
        print("твое слово", word_hard)
        print("Говори...")
        
        recording = sd.rec(
            int(duration * sample_rate), # длительность записи в сэмплах
            samplerate=sample_rate,      # частота дискретизации
            channels=1,                  # 1 — это моно
            dtype="int16")               # формат аудиоданных
        sd.wait()  # ждём завершения записи

        wav.write("output.wav", sample_rate, recording)
        print("Запись завершена, теперь распознаём...")

        recognizer = sr.Recognizer()
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)
            print(audio)

        try:
            text = recognizer.recognize_google(audio, language="en-US")
            
        
            translator = Translator()
            translated = translator.translate(text, dest = 'ru')  # здесь 'en' — это английский
            if word_hard == text:
                print('правильно')
                score += 200
            
            else: 
                print("неправильно")
                score -= 200
        except sr.UnknownValueError:             # - если Google не понял речь (шум, молчание)
            print("Не удалось распознать речь.")
        except sr.RequestError as e:             # - если нет интернета или API недоступен
            print(f"Ошибка сервиса: {e}")
        except Exception as e:
            print(f"Ошибка {e}")
        print(score, "score")






    
    