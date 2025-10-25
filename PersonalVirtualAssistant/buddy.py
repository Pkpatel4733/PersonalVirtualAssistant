import pyttsx3
import speech_recognition as sr
import datetime
import webbrowser
import wikipedia
import pywhatkit

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice',voices[1].id)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def WishMe():
       
    hour = int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        speak("good morning buddy")

    elif hour>=12 and hour<18:
         speak("good afternoon buddy")

    else:
         speak("good evening buddy")


    speak (" how can i help you ")

def takeCommand():
        r = sr.Recognizer()
        with sr.Microphone() as source:
                print("listenig.....")
                r.pause_threshold = 1
                audio = r.listen(source)
  
        try:
            print("processing.....")
            query = r.recognize_google(audio , language ='en-in')
            print(f"usre: {query}\n")
    
        except Exception as e:
            print(e)
            print ("sey that again")
            return "None"
        return query   
if __name__ == "__main__" :
    WishMe()
    while True:
        query= takeCommand().lower()
          
        if 'open google' in query:
             speak(" opening google ")
             webbrowser.open("google.com")
        elif 'open youtube' in query:
             speak(" opening youtube ")
             webbrowser.open("youtube.com")
        elif 'open facebook' in query:
             speak(" opening facebook ")
             webbrowser.open("facebook.com")
        elif 'open github' in query:
             speak(" opening github ")
             webbrowser.open("github.com")
        elif 'open brave' in query:
             speak(" opening brave browser ")
             webbrowser.open("brave.com")
        elif 'open whatsapp' in query:
             speak(" opening whatsapp ")
             webbrowser.open("whatsappweb.com")
        elif 'who are you' in query:
             speak(" I am your virtual assistant ")
        elif 'what is your name' in query:
             speak(" my name is buddy ")
        elif 'which day' in query:
              day = datetime.datetime.today().weekday() + 1
      
              Day_dict = {1: ' Monday ', 2: ' Tuesday ',3: 'Wednesday', 4: ' Thursday ',5: ' Friday ', 6: ' Saturday ', 7: ' Sunday '}
     
              if day in Day_dict.keys():
                    day_of_the_week = Day_dict[day]
                    print(day_of_the_week)
                    speak(" The day is " + day_of_the_week)
 
        elif 'what is time' in query:
             time = str(datetime.datetime.now())
             print(time)
             hour = time[11:13]
             min = time[14:16]
             speak(" The time is " + hour + " Hours and " + min + "Minutes ")  
        elif 'play' in query:
             speak('playing' + query)
             pywhatkit.playonyt(query)
        elif 'by wikipedia' in query:
             speak(" Checking the wikipedia ")
             query = query.replace(" wikipedia ", "")
             result = wikipedia.summary(query, sentences=4)
             speak(" According to wikipedia ")
             speak(result)  
        elif 'goodbye ' in query:
             speak("good bye buddy see you soon")
             break
