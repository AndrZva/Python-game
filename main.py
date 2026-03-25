import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import time
import random

duration = 5  # секунды записи
sample_rate = 44100

words_by_level = {
    "easy": ["кот", "собака", "яблоко", "молоко", "солнце"],
    "medium": ["банан", "школа", "друг", "окно", "жёлтый"],
    "hard": ["технология", "университет", "информация", "произношение", "воображение"],
    'secret': ['фасоль', 'шиншила', 'глоссарий', 'асфальтоукладчик', 'вкус']
}

topscore=0
comboscore=0
while True:
    score=0
    hearts=4

    #ПРИВЕТСТВИЕ
    print("Добро пожаловать в игру <<Говори правильно>> ABC")
    time.sleep(3)
    if topscore>0:
        print(f'Лучший результат: {topscore} 🏆 ')
    print(f'Серия побед: {comboscore} ','🙀')
    time.sleep(1)
    print('='*25)
    print("Перед началом игры выбери сложность: easy / medium / hard")
    level=input('>> ').lower()
    while level not in words_by_level:
        print('Такого уровня нет. Введи: easy / medium / hard')
        level=input('>> ').lower()

    word_list=words_by_level[level]
    
    #ИГРА
    for i in range(len(word_list)):
        print(f'Оставшиеся жизни: ❤ {hearts} \nСчет: ♦ {score}')
        if hearts==0:
            print("Какая досада! Придется начать сначала 😭")
            break
        task=random.choice(word_list)

        word_list.remove(task)
        print('Тебе нужно назвать на английском слово <',task,'>')
        time.sleep(2)
        print('Приготовься! ✋')
        time.sleep(2)

        #ЗАПИСЬ
        print("Говори...")
        recording = sd.rec(
        int(duration * sample_rate), # длительность записи в сэмплах
        samplerate=sample_rate,      # частота дискретизации
        channels=1,                  # 1 — это моно
        dtype="int16")               # формат аудиоданных
        sd.wait()  # ждём завершения записи
        wav.write("output.wav", sample_rate, recording)
        print("Запись завершена, теперь проверяем...")
        recognizer = sr.Recognizer()
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)

        #СКАЗАННОЕ
        try:
            text = recognizer.recognize_google(audio, language="en-EN")
            print("Ты сказал: ",text)
        except sr.UnknownValueError:             # - если Google не понял речь (шум, молчание)
            print("Не удалось распознать речь.")
        except sr.RequestError as e:             # - если нет интернета или API недоступен
            print(f"Ошибка сервиса: {e}")

        #ПРАВИЛЬНОЕ
        translator=Translator()
        translated=translator.translate(task,dest='en')
        print('Правильное слово: <',translated.text,'>')

        #ПРОВЕРКА
        if text==translated.text:
            score+=1
        else:
            hearts-=1

    time.sleep(2)
    print('='*25)
    print('Смотрим результаты')
    if score==5:
        comboscore+=1
        print('Комбо растет! 📈 ', comboscore)
    if score>topscore:
        topscore=score
        print("Ты побил рекорд!")
    elif score==topscore:
        print("У тебя отлично получается!")
    else:
        print("В следующий раз сможешь лучше!")

    print('*'*15, 'Продолжим?', '*'*15, sep='\n')
    while cont !='да' or cont !='нет':
        cont=input('да / нет >>> ')
    if cont=='нет':
        break
    else:
        cont=''
