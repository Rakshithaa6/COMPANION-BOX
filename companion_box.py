import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import pyjokes
import random
import threading
import time

engine = pyttsx3.init()
engine.setProperty('rate',185)

def speak(text):
    print("Companion:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=0.3)
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio)
        print("You:", command)
        return command.lower()

    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that.")
        return ""

def greet():

    hour = datetime.datetime.now().hour

    if hour < 12:
        speak("Good morning. How are you feeling today?")
    elif hour < 18:
        speak("Good afternoon. What can I help you with?")
    else:
        speak("Good evening. I'm here to assist you.")

def tell_time():
    now = datetime.datetime.now().strftime("%H:%M")
    speak(f"The current time is {now}")

def tell_date():
    today = datetime.date.today()
    speak(f"Today's date is {today}")

def joke():
    speak(pyjokes.get_joke())

def story():

    stories = [
        "A wise person once said kindness is the language everyone understands.",
        "Every sunset brings the promise of a new dawn.",
        "Patience is the companion of wisdom."
    ]

    speak(random.choice(stories))

def health_tip():

    tips = [
        "Drink enough water today.",
        "Take a short walk for fresh air.",
        "Stretch your muscles regularly.",
        "Try deep breathing to relax."
    ]

    speak(random.choice(tips))

def exercise():

    exercises = [
        "Try stretching your arms for thirty seconds.",
        "Rotate your shoulders slowly to relax.",
        "Take five deep breaths.",
        "Stand up and walk around for a minute."
    ]

    speak(random.choice(exercises))

def affirmation():

    affirmations = [
        "You are capable of amazing things.",
        "Today will be a good day.",
        "You are stronger than you think.",
        "Believe in yourself."
    ]

    speak(random.choice(affirmations))

def wiki():

    speak("What should I search?")
    topic = listen()

    if topic:

        try:
            result = wikipedia.summary(topic, sentences=2)
            speak(result)

        except:
            speak("I couldn't find information on that.")

def reminder_timer(message, seconds):

    time.sleep(seconds)
    speak(f"Reminder. {message}")

def medicine_reminder():

    speak("Which medicine should I remind you about?")
    medicine = listen()

    speak("After how many minutes should I remind you?")
    try:
        minutes = int(input("Minutes: "))
    except:
        speak("That didn't sound like a number.")
        return

    message = f"It's time to take your medicine {medicine}"

    threading.Thread(
        target=reminder_timer,
        args=(message, minutes*60),
        daemon=True
    ).start()

    speak("Medicine reminder set.")

def mood_check():

    speak("How are you feeling today?")
    mood = listen()

    if "sad" in mood:
        speak("I'm here for you. Maybe a short walk or some music could help.")
    elif "happy" in mood:
        speak("That's wonderful to hear!")
    else:
        speak("Thank you for sharing.")

def memory_game():

    items = ["apple","banana","dog","car","book"]

    speak("I will say three items. Try to remember them.")

    selected = random.sample(items,3)

    speak(", ".join(selected))

    time.sleep(5)

    speak("What were the items?")
    answer = input("Type items: ").lower()

    if all(item in answer for item in selected):
        speak("Great memory!")
    else:
        speak(f"The correct items were {', '.join(selected)}")

def emergency():

    speak("Emergency mode activated. Please contact your emergency support.")

def conversation():

    responses = [
        "That's interesting. Tell me more.",
        "I see. What else would you like to talk about?",
        "I'm listening.",
        "That sounds good."
    ]

    speak(random.choice(responses))

def main():

    speak("Welcome to your intelligent Companion Box.")
    greet()

    while True:

        speak("What would you like to do?")
        command = listen()

        if "time" in command:
            tell_time()

        elif "date" in command:
            tell_date()

        elif "joke" in command:
            joke()

        elif "story" in command:
            story()

        elif "health" in command:
            health_tip()

        elif "exercise" in command:
            exercise()

        elif "affirmation" in command:
            affirmation()

        elif "medicine" in command or "reminder" in command:
            medicine_reminder()

        elif "mood" in command:
            mood_check()

        elif "wikipedia" in command or "search" in command:
            wiki()

        elif "memory game" in command:
            memory_game()

        elif "emergency" in command:
            emergency()

        elif "exit" in command or "stop" in command:
            speak("Goodbye. Take care.")
            break

        else:
            conversation()

if __name__ == "__main__":
    main()