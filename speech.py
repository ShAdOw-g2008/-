import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random
import time

duration = 5  # секунды записи
sample_rate = 44100
point = 0
error = 0

words_by_level = {
    "easy": ["кот", "собака", "яблоко", "молоко", "солнце"],
    "medium": ["банан", "школа", "друг", "окно", "жёлтый"],
    "hard": ["технология", "университет", "информация", "произношение", "воображение"]
}

print("Добро пожаловать в игру 'Говори правильно'")
print("Выберите уровень: easy, medium, hard")
level = input().lower()
while level not in words_by_level:
    print("Выберите уровень: easy, medium, hard")
    level = input().lower()

word_list = words_by_level[level]
random.shuffle(word_list)

print("Вы выбрали уровень:", level.capitalize())
print("Вы увидите слово на русском а вам надо правильно назвать егона английском. За правильный ответ вы получите балл. После трех ошибок игра закончится")
time.sleep(3)
recognizer = sr.Recognizer()
translator = Translator()

for word in word_list:
    print("Слово:", word)
    print("Говори...")
    recording = sd.rec(
        int(duration * sample_rate),  # длительность записи в сэмплах
        samplerate=sample_rate,  # частота дискретизации
        channels=1,  # 1 — это моно
        dtype="int16")  # формат аудиоданных
    sd.wait()  # ждём завершения записи
    wav.write("output.wav", sample_rate, recording)
    print("Запись завершена, теперь распознаём...")

    try:
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)
        text = recognizer.recognize_google(audio, language="en-US").lower()
        translated = translator.translate(word,src = "ru", dest="en").text.lower()  # здесь 'en' — это английский
        print("🌍 Перевод на английский:", translated)
        print("Ты сказал:", text)
        if text == translated:
            point += 1
            print("Ты молодец!")
        else:
            error += 1
            print(f"Ты ошибся. Количество ошибок {error}/3")
        if error >= 3:
            print("Игра окончена")
            break
    except sr.UnknownValueError:  # - если Google не понял речь (шум, молчание)
        print("Не удалось распознать речь.")
    except sr.RequestError as e:  # - если нет интернета или API недоступен
        print(f"Ошибка сервиса: {e}")
print("Игра закончена. Ваши баллы за игру:", point, "Количество ошибок:", error)