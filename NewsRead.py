import requests
import json
import pyttsx3
import pyttsx4

engine = pyttsx4.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

def speak(audio):
    print(f"Speaking: {audio}")  # debug
    engine.say(audio)
    engine.runAndWait()  # flush speech queue

def latestnews():
    api_dict = {
        "business": "https://newsdata.io/api/1/latest?apikey=pub_98ae06a69be441ada6160b03aaa02195&q=business",
        "entertainment": "https://newsdata.io/api/1/latest?apikey=pub_98ae06a69be441ada6160b03aaa02195&q=entertainment",
        "health": "https://newsdata.io/api/1/latest?apikey=pub_98ae06a69be441ada6160b03aaa02195&q=health",
        "science": "https://newsdata.io/api/1/latest?apikey=pub_98ae06a69be441ada6160b03aaa02195&q=science",
        "sports": "https://newsdata.io/api/1/latest?apikey=pub_98ae06a69be441ada6160b03aaa02195&q=sports",
        "technology": "https://newsdata.io/api/1/latest?apikey=pub_98ae06a69be441ada6160b03aaa02195&q=technology"
    }

    speak("Which field news do you want? Business, health, technology, sports, entertainment, or science?")
    field = input("Type field news that you want: ").strip().lower()

    url = api_dict.get(field)
    if not url:
        print("URL not found for this category.")
        return

    response = requests.get(url)
    if response.status_code != 200:
        print("Error fetching news:", response.status_code)
        return

    news = response.json()
    if "results" not in news:
        print("Unexpected API response:", news)
        return

    speak("Here are the latest news headlines.")
    for i, article in enumerate(news["results"][:5], start=1):  
        title = article.get("title", "No Title")
        link = article.get("link", "")
        
        print(f"{i}. {title}")
        speak(title)
        print(f"For more info visit: {link}")

        a = input("[press 1 to continue] and [press 2 to stop]: ")
        if str(a) == "2":
            break

    speak("That's all.")
