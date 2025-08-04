from time import strftime

import speech_recognition as sr
import os

import win32com
import win32com.client as win32
import webbrowser
import datetime as dt

speaker = win32com.client.Dispatch("SAPI.SpVoice")

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.pause_threshold = 1
        # r.energy_threshold = 300
        # r.dynamic_energy_threshold = False
        audio = r.listen(source)
        try:
            query = r.recognize_google(audio, language='en-in')
            print(f"user said: {query}")
            return query
        except Exception as e:
            return "Some error Occurred Sorry from jarvis"

if __name__ == '__main__':
    print('PyCharm')
    speaker.Speak("Hello I am Jarvis AI")
    while True:
        print("Listening...")
        query = takeCommand()
        sites = [["youtube","https://www.youtube.com"],["google","https://www.google.com"]]
        for site in sites:
            if f"Open {site[0]}".lower() in query.lower():
                speaker.Speak(f"Opening {site[0]} Boss Harsh")
                webbrowser.open(site[1])
            # speaker.Speak(query)

        if "open music".lower() in query.lower():
            musicPath = r"C:\Users\USER\Downloads\Lodusong\marad.mp3"
            os.startfile(musicPath)

        elif "the time".lower() in query.lower():
            hour = dt.datetime.now().strftime("%H")
            minute = dt.datetime.now().strftime("%M")
            speaker.Speak(f"Harsh Boss the time is {hour} bajke {minute} minute")


        elif "open camera".lower() in query.lower():
            os.system("start microsoft.windows.camera:")

        elif "open telegram".lower() in query.lower():
            os.startfile(r"C:\Users\USER\Desktop\Telegram Desktop.lnk")

        # sk - proj - L8NY_MJ1q9EADVCIkh7FNuDoKGIzuN_0HT7PdiG6Nz - U3B5CT5tSEa44NnEPTj6hyB - glT - sUOT3BlbkFJH - 8
        # dKpnTLmVO1BoreS_K0S8Zr3U9ozvK4q68qSQHFWLDzW6ALQi4uYvi2LlxAvcmya9BcnAEIA