import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser
import os
import pyautogui
import requests
import random 
import pyjokes
import wolframalpha
import json
from requests import get
from gtts import gTTS
import playsound
from bs4 import BeautifulSoup
import psutil
import imdb
import cv2
import pywikihow
import speedtest
import twilio
from twilio.rest import Client
import sys
import time
import eel
import pyttsx4
import wikipedia
wikipedia.set_lang("en")
wikipedia.API_URL = 'https://en.wikipedia.org/w/api.php'

from intro import play_gif

play_gif

engine = pyttsx4.init('sapi5')
voices = engine.getProperty('voices')
# print(voices[0].id)
engine.setProperty('voice',voices[0].id)
eel.init("web")



def speak(audio):
    engine.say(audio)
    engine.runAndWait()




    
    



    
 

    
    

def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        speak("Good Morning!")

    elif hour>=12 and hour<18:
        speak("Good Afternoon!")

    else:
        speak("I am jarvis Sir. Please tell me how may I help you")
    


        
    

def takeCommand():

    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language ='en-in')
        print(f"User said:  {query}\n")

    except Exception as e:
        print(e)

        print("Say that again please...")
        return "None"
    return query
app = wolframalpha.Client("LPXXGK-UQ6PLP8E59")

if __name__=="__main__":
    wishMe()
    while True:
     query = takeCommand().lower()

    
         


     

     if 'open google' in query:
         webbrowser.open("google.com")
     elif "open youtube" in query:
         webbrowser.open("youtube.com")
     elif "play music" in query:
         music = "c:\\Users\\acer\\Music"
         songs = os.listdir(music)
         s = random.randint(0,1)
         os.startfile(os.path.join(music,songs[s]))       

     
            
         

     elif 'the time' in query:
         strTime = datetime.datetime.now().strftime("%H:%M:%S")
         speak(f" Sir,the time is {strTime}")
     elif 'the date' in query or 'today date   ' in query:
         strDate=datetime.datetime.now().strftime("%m /%d /%y") 
         speak(f"sir, the date is {strDate}")
     elif'finally sleep' in query:
         speak("Going TO sleep ,sir")
         sys.exit()    
     
     


     elif 'open code' in query:
         codePath ="C:\\Users\\acer\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe "
         os.startfile(codePath)
     elif 'open chrome' in query:
         codePath = "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe"    
         os.startfile(codePath)
     elif 'open paint'in query:
          codePath= "C:\\WINDOWS\\system32\\mspaint.exe  "
          os.startfile(codePath)
     elif 'open notepad' in query:
         codePath="C:\\WINDOWS\\system32\\notepad.exe"
         os.startfile(codePath)
     elif 'draw a line' in query:
         pyautogui.moveTo(x=400,y=300,duration=1)
         pyautogui.leftClick
         pyautogui.dragRel(400,0,1)  
     
          
     
     elif 'type' in query:
         query=query.replace("type","")
         pyautogui.typewrite(f"{query}",0.1)    
    

     
     elif "google" in query:
         from SearchNow import searchGoogle
         searchGoogle(query)
     elif  "youtube" in query:
         from SearchNow import searchYoutube
         searchYoutube(query)
    
     elif "wikipedia" in query:
         from SearchNow import searchwikipedia
         searchwikipedia(query)  
     elif    "play a game" in query:
         from game import game_play
         game_play()
    

     



     elif "remember that" in query:
         rememberMessage = query.replace("remember that","")
         rememberMessage = query.replace("jarvis","")
         speak("You told me  to remember that"+rememberMessage)
         remember=open("Remember.txt","w")
         remember.write(rememberMessage)
         remember.close()
     elif "what do you remember" in query:
         remember = open("Remember.txt","r")
         speak("you told me to remember that" + remember.read())
     

     elif "news" in query:
         from NewsRead import latestnews
         latestnews()  
     elif 'joke' in query: 
         speak(pyjokes.get_joke())   
     elif'calculate' in query:
         speak("what should i calculate")
         gh = takeCommand().lower()
         res = app.query(gh)
         speak(next(res.results).text)   
     
     elif "ip address" in query:
         ip = get('https://api.ipify.org').text
         print(f"Your ip address is{ip}")
         speak(f"Your ip address is{ip}")
     elif "open camera" in query:
         cap = cv2.VideoCapture(0)
         while True:
             ret, img = cap.read()
             cv2.imshow('webcam',img)
             k=cv2.waitKey(50)
             if k==27:
                 break;
         cap.release()
         cv2.destroyAllWindows

     elif "how much power left" in query or "how much power we have" in query or "battery" in query:
         battery = psutil.sensors_battery()    
         percentage = battery.percent
         speak(f"sir our system have {percentage} percent battery") 

     
         
           
     elif "open mobile camera"in query:
         import urllib.request
         import numpy as np
         import time
         URL ="http://192.168.43.1:8080/shot.jpg"
         while True:
             img_arr = np.array(bytearray(urllib.request.urlopen(URL).read()),dtype=np.uint8)
             img = cv2.imdecode(img_arr,-1)
             cv2.imshow('IPWebcam',img)
             q=cv2.waitKey(1)
             if q == ord("q"):
                 break;
         cv2.destroyAllWindows()
     elif "send message" in query:
         speak("sir what should i say")
         msz=takeCommand()

         account_sid ="AC6b18e60b04c63f65f39805ddb95e3aba"
         auth_token = "03737dd9dab7b82accadbcb98279165f"

         client= Client(account_sid,auth_token)
         message = client.messages \
            .create(
                 body= msz,
                 from_="+14053579143",
                 to="+919816927302"
            )
         print(message.sid) 
     elif "take screenshot" in   query:
         speak("tell me the name for the file")
         name = takeCommand().lower()
         time.sleep(3)
         img = pyautogui.screenshot()
         img.save(f"{name}.png")   
         speak("screenshot saved") 
     elif ' in wikipedia' in query.lower():
         speak("Searching Wikipedia...")
         query = query.replace("what is", "").replace("wikipedia", "").strip()
     try:
        
        wikipedia.API_URL = 'https://en.wikipedia.org/w/api.php'
        results = wikipedia.summary(query, sentences=2)
        speak("According to Wikipedia")
        print(results)
        speak(results)
     except Exception as e:
        speak("Wikipedia is not responding right now. Let me try another way.")
        try:
           
            url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{query.replace(' ', '_')}"
            response = requests.get(url, timeout=5)
            data = response.json()
            if "extract" in data:
                print(data["extract"])
                speak(data["extract"])
            else:
                speak("Sorry, I couldn't find any details on that topic.")
        except Exception as ex:
            print("Error:", ex)
            speak("Sorry, I am unable to connect to Wikipedia right now.")
  

    
     
           
     
    
        
               
          

 