import pyttsx3
import speech_recognition as sr
import random
import pyttsx4
engine = pyttsx4.init('sapi5')
voices = engine.getProperty('voices')
# print(voices[0].id)
engine.setProperty('voice',voices[0].id)


def speak(audio):
    engine.say(audio)
    engine.runAndWait()
    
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

def game_play():
    speak("LETS PLAYY")
    print("LETS PLAYYYYYYYY")
    i = 0
    Me_score = 0
    Com_score = 0

    while(i<5):
        choose =("rock","paper","scissor")
        com_choose = random.choice(choose)
        query = takeCommand().lower()
        if (query == "rock"):
            if(com_choose =="rock"):
                speak("ROCK")
                print(f"Score:- Me :-{Me_score} : Com :- {Com_score}")
            elif(com_choose == "paper"):
                speak("Paper")
                Com_score += 1
                
                print(f"Score:- Me :-{Me_score} : Com :- {Com_score}")
            else:
                speak("Scissors")
                Me_score += 1
                
                print(f"Score:- Me :-{Me_score} : Com :- {Com_score}")
        elif (query == "paper"):
            if(com_choose == "rock"):
                speak("Rock")
                Me_score += 1
                
                print(f"Score:- Me :-{Me_score} : Com :- {Com_score}")

            elif (com_choose =="paper"):
                print(f"Score:- Me :-{Me_score} : Com :- {Com_score}")
                speak("paper")
                
                print(f"Score:- Me :-{Me_score} : Com :- {Com_score}")
            else:
                speak("Scissors")
                Com_score +=1
                
                print(f"Score:- Me :-{Me_score} : Com :- {Com_score}")

        elif(query =="scissors"or query=="scissor"):
           if(com_choose == "rock"):
               speak("ROCK")
               Com_score += 1
               print(f"Score:- Me :- {Me_score} : COM:-{Com_score}")
        elif(com_choose == "paper"):
            speak("paper")
            Me_score += 1
            print(f"Score:- Me :- {Me_score}: COM :- {Com_score}")
        else:
            speak("Scissors")
            print(f"Score:- Me :- {Me_score} : COM:- {Com_score}")
            i +=1
            print(f"FINAL SCORE :- Me :- {Me_score} : COM :-{Com_score}")       
              
              



              
