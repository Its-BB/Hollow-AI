import utils.http_session
import utils.transport
import utils.session
import cv2
import mediapipe as mp
import pyautogui
import DictApp
import requests
from bs4 import BeautifulSoup
from SearchNow import searchYoutube
import pyttsx3
import wikipedia
import re
import pygame
import time
import os.path
import playsound
import wolframalpha
import speech_recognition as sr
import webbrowser
import datetime
import os
import threading

TALKING = False

class imageHandler:
    def __init__(self):
        self.pics = dict()

    def loadFromFile(self, filename, id=None):
        if id == None: id = filename
        self.pics[id] = pygame.image.load(filename).convert()

    def loadFromSurface(self, surface, id):
        self.pics[id] = surface.convert_alpha()

    def render(self, surface, id, position=None, clear=False, size=None):
        if clear == True:
            surface.fill((5, 2, 23))  #

        if position == None:
            picX = int(surface.get_width() / 2 - self.pics[id].get_width() / 2)
        else:
            picX = position[0]
            picY = position[1]

        if size == None:
            surface.blit(self.pics[id], (picX, picY))  #

        else:
            surface.blit(pygame.transform.smoothscale(self.pics[id], size), (picX, picY))

pygame.display.init()
pygame.display.set_caption("HOLLOW")
screen = pygame.display.set_mode((1000,600), pygame.RESIZABLE) #uncomment this line for smaller window
handler = imageHandler()

def display():
    #non speaking one
    handler.loadFromFile("./pyframesn/1.jpg", "1")
    handler.loadFromFile("./pyframesn/2.jpg", "2")
    handler.loadFromFile("./pyframesn/3.jpg", "3")
    handler.loadFromFile("./pyframesn/4.jpg", "4")
    handler.loadFromFile("./pyframesn/5.jpg", "5")
    handler.loadFromFile("./pyframesn/6.jpg", "6")
    handler.loadFromFile("./pyframesn/7.jpg", "7")
    handler.loadFromFile("./pyframesn/8.jpg", "8")
    handler.loadFromFile("./pyframesn/9.jpg", "9")
    handler.loadFromFile("./pyframesn/10.jpg", "10")
    handler.loadFromFile("./pyframesn/11.jpg", "11")
    handler.loadFromFile("./pyframesn/12.jpg", "12")
    handler.loadFromFile("./pyframesn/13.jpg", "13")
    handler.loadFromFile("./pyframesn/14.jpg", "14")
    handler.loadFromFile("./pyframesn/15.jpg", "15")
    handler.loadFromFile("./pyframesn/16.jpg", "16")
    handler.loadFromFile("./pyframesn/17.jpg", "17")
    handler.loadFromFile("./pyframesn/18.jpg", "18")
    handler.loadFromFile("./pyframesn/19.jpg", "19")
    handler.loadFromFile("./pyframesn/20.jpg", "20")
    handler.loadFromFile("./pyframesn/21.jpg", "21")
    handler.loadFromFile("./pyframesn/22.jpg", "22")
    handler.loadFromFile("./pyframesn/23.jpg", "23")
    handler.loadFromFile("./pyframesn/24.jpg", "24")
    handler.loadFromFile("./pyframesn/25.jpg", "25")
    handler.loadFromFile("./pyframesn/26.jpg", "26")
    handler.loadFromFile("./pyframesn/27.jpg", "27")
    handler.loadFromFile("./pyframesn/28.jpg", "28")
    handler.loadFromFile("./pyframesn/29.jpg", "29")
    handler.loadFromFile("./pyframesn/30.jpg", "30")
    handler.loadFromFile("./pyframesn/31.jpg", "31")
    handler.loadFromFile("./pyframesn/32.jpg", "32")
    handler.loadFromFile("./pyframesn/33.jpg", "33")
    handler.loadFromFile("./pyframesn/34.jpg", "34")
    handler.loadFromFile("./pyframesn/35.jpg", "35")
    handler.loadFromFile("./pyframesn/36.jpg", "36")
    handler.loadFromFile("./pyframesn/37.jpg", "37")
    handler.loadFromFile("./pyframesn/38.jpg", "38")
    handler.loadFromFile("./pyframesn/39.jpg", "39")
    handler.loadFromFile("./pyframesn/40.jpg", "40")
    handler.loadFromFile("./pyframesn/41.jpg", "41")
    handler.loadFromFile("./pyframesn/42.jpg", "42")
    handler.loadFromFile("./pyframesn/43.jpg", "43")
    handler.loadFromFile("./pyframesn/44.jpg", "44")
    handler.loadFromFile("./pyframesn/45.jpg", "45")
    handler.loadFromFile("./pyframesn/46.jpg", "46")
    handler.loadFromFile("./pyframesn/47.jpg", "47")
    handler.loadFromFile("./pyframesn/48.jpg", "48")
    handler.loadFromFile("./pyframesn/49.jpg", "49")
    handler.loadFromFile("./pyframesn/50.jpg", "50")
    handler.loadFromFile("./pyframesn/51.jpg", "51")
    handler.loadFromFile("./pyframesn/52.jpg", "52")
    handler.loadFromFile("./pyframesn/53.jpg", "53")
    handler.loadFromFile("./pyframesn/54.jpg", "54")
    handler.loadFromFile("./pyframesn/55.jpg", "55")
    handler.loadFromFile("./pyframesn/56.jpg", "56")
    handler.loadFromFile("./pyframesn/57.jpg", "57")
    handler.loadFromFile("./pyframesn/58.jpg", "58")
    handler.loadFromFile("./pyframesn/59.jpg", "59")
    handler.loadFromFile("./pyframesn/60.jpg", "60")
    handler.loadFromFile("./pyframesn/61.jpg", "61")
    handler.loadFromFile("./pyframesn/62.jpg", "62")
    handler.loadFromFile("./pyframesn/63.jpg", "63")
    handler.loadFromFile("./pyframesn/64.jpg", "64")
    handler.loadFromFile("./pyframesn/65.jpg", "65")
    handler.loadFromFile("./pyframesn/66.jpg", "66")
    handler.loadFromFile("./pyframesn/67.jpg", "67")
    handler.loadFromFile("./pyframesn/68.jpg", "68")
    handler.loadFromFile("./pyframesn/69.jpg", "69")
    handler.loadFromFile("./pyframesn/70.jpg", "70")
    handler.loadFromFile("./pyframesn/71.jpg", "71")
    handler.loadFromFile("./pyframesn/72.jpg", "72")
    handler.loadFromFile("./pyframesn/73.jpg", "73")
    handler.loadFromFile("./pyframesn/74.jpg", "74")
    handler.loadFromFile("./pyframesn/75.jpg", "75")
    handler.loadFromFile("./pyframesn/76.jpg", "76")

    # lighter file for speaking hollow
    handler.loadFromFile("./pyframess/frame_00_delay-0.04s.jpg", "77")
    handler.loadFromFile("./pyframess/frame_01_delay-0.04s.jpg", "78")
    handler.loadFromFile("./pyframess/frame_02_delay-0.04s.jpg", "79")
    handler.loadFromFile("./pyframess/frame_03_delay-0.04s.jpg", "80")
    handler.loadFromFile("./pyframess/frame_04_delay-0.04s.jpg", "81")
    handler.loadFromFile("./pyframess/frame_05_delay-0.04s.jpg", "82")
    handler.loadFromFile("./pyframess/frame_06_delay-0.04s.jpg", "83")
    handler.loadFromFile("./pyframess/frame_07_delay-0.04s.jpg", "84")
    handler.loadFromFile("./pyframess/frame_08_delay-0.04s.jpg", "85")
    handler.loadFromFile("./pyframess/frame_09_delay-0.04s.jpg", "86")
    handler.loadFromFile("./pyframess/frame_10_delay-0.04s.jpg", "87")
    handler.loadFromFile("./pyframess/frame_11_delay-0.04s.jpg", "88")
    handler.loadFromFile("./pyframess/frame_12_delay-0.04s.jpg", "89")
    handler.loadFromFile("./pyframess/frame_13_delay-0.04s.jpg", "90")
    handler.loadFromFile("./pyframess/frame_14_delay-0.04s.jpg", "91")
    handler.loadFromFile("./pyframess/frame_15_delay-0.04s.jpg", "92")
    handler.loadFromFile("./pyframess/frame_16_delay-0.04s.jpg", "93")
    handler.loadFromFile("./pyframess/frame_17_delay-0.04s.jpg", "94")
    handler.loadFromFile("./pyframess/frame_18_delay-0.04s.jpg", "95")
    handler.loadFromFile("./pyframess/frame_19_delay-0.04s.jpg", "96")
    handler.loadFromFile("./pyframess/frame_20_delay-0.04s.jpg", "97")
    handler.loadFromFile("./pyframess/frame_21_delay-0.04s.jpg", "98")
    handler.loadFromFile("./pyframess/frame_22_delay-0.04s.jpg", "99")
    handler.loadFromFile("./pyframess/frame_23_delay-0.04s.jpg", "100")
    handler.loadFromFile("./pyframess/frame_24_delay-0.04s.jpg", "101")
    handler.loadFromFile("./pyframess/frame_25_delay-0.04s.jpg", "102")
    handler.loadFromFile("./pyframess/frame_26_delay-0.04s.jpg", "103")
    handler.loadFromFile("./pyframess/frame_27_delay-0.04s.jpg", "104")
    handler.loadFromFile("./pyframess/frame_28_delay-0.04s.jpg", "105")
    handler.loadFromFile("./pyframess/frame_29_delay-0.04s.jpg", "106")
    handler.loadFromFile("./pyframess/frame_30_delay-0.04s.jpg", "107")
    handler.loadFromFile("./pyframess/frame_31_delay-0.04s.jpg", "108")
    handler.loadFromFile("./pyframess/frame_32_delay-0.04s.jpg", "109")
    handler.loadFromFile("./pyframess/frame_33_delay-0.04s.jpg", "110")
    handler.loadFromFile("./pyframess/frame_34_delay-0.04s.jpg", "111")
    handler.loadFromFile("./pyframess/frame_35_delay-0.04s.jpg", "112")
    handler.loadFromFile("./pyframess/frame_36_delay-0.04s.jpg", "113")
    handler.loadFromFile("./pyframess/frame_37_delay-0.04s.jpg", "114")
    handler.loadFromFile("./pyframess/frame_38_delay-0.04s.jpg", "115")
    handler.loadFromFile("./pyframess/frame_39_delay-0.04s.jpg", "116")
    handler.loadFromFile("./pyframess/frame_40_delay-0.04s.jpg", "117")
    handler.loadFromFile("./pyframess/frame_41_delay-0.04s.jpg", "118")
    handler.loadFromFile("./pyframess/frame_42_delay-0.04s.jpg", "119")
    handler.loadFromFile("./pyframess/frame_43_delay-0.04s.jpg", "120")
    handler.loadFromFile("./pyframess/frame_44_delay-0.04s.jpg", "121")
    handler.loadFromFile("./pyframess/frame_45_delay-0.04s.jpg", "122")
    handler.loadFromFile("./pyframess/frame_46_delay-0.04s.jpg", "123")
    handler.loadFromFile("./pyframess/frame_47_delay-0.04s.jpg", "124")
    handler.loadFromFile("./pyframess/frame_48_delay-0.04s.jpg", "125")
    handler.loadFromFile("./pyframess/frame_49_delay-0.04s.jpg", "126")
    handler.loadFromFile("./pyframess/frame_50_delay-0.04s.jpg", "127")
    handler.loadFromFile("./pyframess/frame_51_delay-0.04s.jpg", "128")
    handler.loadFromFile("./pyframess/frame_52_delay-0.04s.jpg", "129")
    handler.loadFromFile("./pyframess/frame_53_delay-0.04s.jpg", "130")
    handler.loadFromFile("./pyframess/frame_54_delay-0.04s.jpg", "131")
    handler.loadFromFile("./pyframess/frame_55_delay-0.04s.jpg", "132")
    handler.loadFromFile("./pyframess/frame_56_delay-0.04s.jpg", "133")
    handler.loadFromFile("./pyframess/frame_57_delay-0.04s.jpg", "134")
    handler.loadFromFile("./pyframess/frame_58_delay-0.04s.jpg", "135")
    handler.loadFromFile("./pyframess/frame_59_delay-0.04s.jpg", "136")
    handler.loadFromFile("./pyframess/frame_60_delay-0.04s.jpg", "137")
    handler.loadFromFile("./pyframess/frame_61_delay-0.04s.jpg", "138")
    handler.loadFromFile("./pyframess/frame_62_delay-0.04s.jpg", "139")
    handler.loadFromFile("./pyframess/frame_63_delay-0.04s.jpg", "140")
    handler.loadFromFile("./pyframess/frame_64_delay-0.04s.jpg", "141")
    handler.loadFromFile("./pyframess/frame_65_delay-0.04s.jpg", "142")
    handler.loadFromFile("./pyframess/frame_66_delay-0.04s.jpg", "143")
    handler.loadFromFile("./pyframess/frame_67_delay-0.04s.jpg", "144")
    handler.loadFromFile("./pyframess/frame_68_delay-0.04s.jpg", "145")
    handler.loadFromFile("./pyframess/frame_69_delay-0.04s.jpg", "146")
    handler.loadFromFile("./pyframess/frame_70_delay-0.04s.jpg", "147")
    handler.loadFromFile("./pyframess/frame_71_delay-0.04s.jpg", "148")
    handler.loadFromFile("./pyframess/frame_72_delay-0.04s.jpg", "149")
    handler.loadFromFile("./pyframess/frame_73_delay-0.04s.jpg", "150")
    handler.loadFromFile("./pyframess/frame_74_delay-0.04s.jpg", "151")
    handler.loadFromFile("./pyframess/frame_75_delay-0.04s.jpg", "152")

display()

def face():
    A = 240
    B = -5
    x = 550
    y = 550

    Count = 1

    handler.render(screen, "1", (A, B), True, (x, y))
    pygame.display.update(30, 300, 1024, 768)
    time.sleep(.2)
    handler.render(screen, "2", (A, B), True, (x, y))
    pygame.display.update(30, 300, 1024, 768)
    time.sleep(.2)
    handler.render(screen, "3", (A, B), True, (x, y))
    pygame.display.update(30, 300, 1024, 768)
    time.sleep(.2)
    handler.render(screen, "4", (A, B), True, (x, y))
    pygame.display.update(30, 300, 1024, 768)
    time.sleep(.2)
    handler.render(screen, "5", (A, B), True, (x, y))
    pygame.display.update(30, 300, 1024, 768)
    time.sleep(.2)
    handler.render(screen, "6", (A, B), True, (x, y))
    pygame.display.update(30, 300, 1024, 768)
    time.sleep(.2)
    handler.render(screen, "7", (A, B), True, (x, y))
    pygame.display.update(30, 300, 1024, 768)
    time.sleep(.2)
    handler.render(screen, "8", (A, B), True, (x, y))
    pygame.display.update(30, 300, 1024, 768)
    time.sleep(.2)
    handler.render(screen, "9", (A, B), True, (x, y))
    pygame.display.update(30, 300, 1024, 768)
    time.sleep(.2)
    handler.render(screen, "10", (A, B), True, (x, y))
    pygame.display.update(30, 300, 1024, 768)
    time.sleep(.2)


face()



def setup_microphone():
    r = sr.Recognizer()
    m = None
    input_mic = 'Microphone'  # Use whatever is your desired input
    for i, microphone_name in enumerate(
        sr.Microphone.list_microphone_names()):
        if microphone_name == input_mic:
            m = sr.Microphone(device_index=i)
    return r, m

def speak(audio):
    global TALKING
    engine.say(audio)
    engine.runAndWait()

def wishMe():
    hour = int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        speak("Good Morning!")
    elif 12 <= hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")
    speak("Systems Started")

eye_tracking_enabled = True

def toggle_eye_tracking():
    global eye_tracking_enabled
    if eye_tracking_enabled:
        eye_tracking_enabled = False
        speak("Eye tracking turned off")
    else:
        eye_tracking_enabled = True
        speak("Eye tracking turned on")

WOLFRAM_ALPHA_APP_ID = "H4W9AA-2WWXPPL5JT"

def fetch_wolfram_alpha_result(query):
    try:
        client = wolframalpha.Client(WOLFRAM_ALPHA_APP_ID)
        res = client.query(query)
        result = next(res.results).text
        return result
    except Exception as e:
        print(f"Error fetching result Due to Calculation Issues: {e}")
        return None

def takeCommand():
    # It takes microphone input from the user and returns string output

    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source,timeout=8,phrase_time_limit=8)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")

        if "type" in query:
            text_to_type = query.replace("type", "").strip()

            print(f"Typing: {text_to_type}")

            # Replaces alphabetical characters with special characters
            special_characters = {
                'comma': ',',
                'coma': ',',
                'period': '.',
                'question mark': '?',
                'exclamation mark': '!',
                'colon': ':',
                'semicolon': ';',
                'single quote': "'",
                'double quote': '"',
                'open parenthesis': '(',
                'close parenthesis': ')',
                'open bracket': '[',
                'close bracket': ']',
                'open brace': '{',
                'close brace': '}',
                'ampersand': '&',
                'at symbol': '@',
                'hash symbol': '#',
                'dollar sign': '$',
                'percent sign': '%',
                'caret': '^',
                'asterisk': '*',
                'underscore': '_',
                'hyphen': '-',
                'plus sign': '+',
                'equal sign': '=',
                'less than sign': '<',
                'greater than sign': '>',
                'forward slash': '/',
                'backslash': '\\',
                'pipe': '|',
                'tilde': '~',
                'grave accent': '`',
            }

            for word, char in special_characters.items():
                text_to_type = text_to_type.replace(word, char)

            number_pattern = re.compile(r'\b(?:one|two|three|four|five|six|seven|eight|nine)\s*(?:thousand)?\b', re.IGNORECASE)
            matches = re.findall(number_pattern, text_to_type)
            for match in matches:
                result = fetch_wolfram_alpha_result(match)
                if result is not None:
                    text_to_type = text_to_type.replace(match, result)

            typing_delay = 0.1

            pyautogui.typewrite(text_to_type, interval=typing_delay)
            return "None"

        return query.lower()

    except sr.UnknownValueError:
        print("Say that again please...")
        return "None"

    except sr.RequestError as e:
        print(f"Error during speech recognition: {e}")
        return "None"

def openappweb(query):
    speak("Launching, sir")
    query = query.replace("open", "").replace("holo", "").replace("launch", "").strip()
    
    if query in DictApp.dictapp:
        os.system(f"start {DictApp.dictapp[query]}")
    else:
        webbrowser.open(f"https://www.{query}.com")

def closeappweb(query):
    speak("Closing, sir")
    closed_tabs = False
    
    if "one tab" in query or "1 tab" in query:
        pyautogui.hotkey("ctrl", "w")
        closed_tabs = True

    elif "to tab" in query or "2 tab" in query:
        for _ in range(2):
            pyautogui.hotkey("ctrl", "w")
        closed_tabs = True

    elif any(f"{i} tab" in query for i in range(3, 6)):
        num_tabs = int(next(filter(str.isdigit, query)))
        for _ in range(num_tabs):
            pyautogui.hotkey("ctrl", "w")
        closed_tabs = True

    if not closed_tabs:
        for app, process_name in DictApp.items():
            if app in query:
                os.system(f"taskkill /f /im {process_name}.exe")
                closed_tabs = True
                break

    if closed_tabs:
        speak("All tabs closed")

def eye_controlled_mouse():
    cameraa = cv2.VideoCapture(0)
    face_mesh = mp.solutions.face_mesh.FaceMesh(refine_landmarks=True)
    screen_w, screen_h = pyautogui.size()

    while True:
        if eye_tracking_enabled:  # Check if eye tracking is enabled
            _, frame = cameraa.read()
            frame = cv2.flip(frame, 1)
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            output = face_mesh.process(rgb_frame)
            landmark_points = output.multi_face_landmarks
            frame_h, frame_w, _ = frame.shape
            if landmark_points:
                landmarks = landmark_points[0].landmark
                for id, landmark in enumerate(landmarks[474:478]):
                    x = int(landmark.x * frame_w)
                    y = int(landmark.y * frame_h)
                    cv2.circle(frame, (x, y), 3, (0, 255, 0))
                    if id == 1:
                        screen_x = screen_w * landmark.x
                        screen_y = screen_h * landmark.y
                        pyautogui.moveTo(screen_x, screen_y)
                left = [landmarks[145], landmarks[159]]
                for landmark in left:
                    x = int(landmark.x * frame_w)
                    y = int(landmark.y * frame_h)
                    cv2.circle(frame, (x, y), 3, (0, 255, 255))
                if (left[0].y - left[1].y) < 0.004:
                    pyautogui.click()
                    pyautogui.sleep(1)
            cv2.imshow('Eye Controlled Mouse', frame)
            cv2.waitKey(1)
        else:
            pass

if __name__ == "__main__":
    engine = pyttsx3.init('sapi5')
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)
    engine.setProperty('rate', 180)

    r, m = setup_microphone()
    wishMe()
    mouse_thread = threading.Thread(target=eye_controlled_mouse)
    mouse_thread.start()

    while True:
        query = takeCommand().lower() 
        if "bye" in query:
            speak("Feel free to talk to me again, Bye")
            cv2.destroyAllWindows()
            exit()

        if 'wikipedia' in query:
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=2)
            speak("According to Wikipedia")
            print(results)
            speak(results)

        elif "pause" in query:
            pyautogui.press("k")
            speak("video paused")

        elif "play the video" in query:
            pyautogui.press("k")
            speak("video played")

        elif "mute" in query:
            pyautogui.press("m")
            speak("video muted")

        elif "backspace" in query:
            pyautogui.press("backspace")
            speak("Done")

        elif "enter" in query:
            pyautogui.press("enter")
            speak("Done")

        elif "volume up" in query:
            from keyboard import volumeup

            speak("Turning volume up, sir")
            volumeup()

        if 'open' in query:
            openappweb(query)
        elif "close" in query:
            closeappweb(query)


        elif "volume down" in query:
            from keyboard import volumedown

            speak("Turning volume down, sir")
            volumedown()

        elif 'open google' in query:
            webbrowser.open("https://www.google.com/")

        elif 'open spotify' in query:
            webbrowser.open("https://open.spotify.com/search/")

            openappweb(query)
        elif "close" in query:
            from DictApp import closeappweb

            closeappweb(query)

        elif 'introduce yourself' in query:
            speak("HI, I Am Holo , Your Personal Computer AI Assistant")

        elif "what is your name" in query:
            speak("My Name Is Holo!")

        elif "how are you today" in query:
            speak("Oh I Am Doing Good, Thanks For Asking.")
            
        elif "spotify" in query:
            from SearchNow import searchSpotify
            searchSpotify(query)

        elif "the time" in query:
            strTime = datetime.datetime.now().strftime("%H:%M")
            speak(f"Sir, the time is {strTime}")

        elif "shutdown the system" in query:
            os.system("shutdown /s /t 1")

        elif "restart the system" in query:
            os.system("shutdown /r")

        elif "nice" in query:
            speak("thank you for the compliment")

        elif "calculate" in query:
            from Calculatenumbers import Calc

            query = query.replace("calculate", "")
            query = query.replace("holo", "")
            Calc(query)

        elif "left click" in query:
            pyautogui.click(button='left')

        elif "right click" in query:
            pyautogui.click(button='right')
        
        elif "left click" in query:
            num_clicks = 1
        if "two" in query:
            num_clicks = 2
            pyautogui.click(button='left', clicks=num_clicks)
        elif "to" in query:
            num_clicks = 2
            pyautogui.click(button='left', clicks=num_clicks)
        elif "three" in query:
            num_clicks = 3
            pyautogui.click(button='left', clicks=num_clicks)
        elif "four" in query:
            num_clicks = 4
            pyautogui.click(button='left', clicks=num_clicks)

        elif "temperature" in query:
            search  = "temperature in kochi"
            url = f"https://www.google.com/search?q={search}"
            r = requests.get(url)
            data = BeautifulSoup(r.text, "html.parser")
            temp = data.find("div", class_="BNeawe").text
            speak(f"current{search} is {temp}")

        elif "thank you" in query:
            speak("you're Welcome")
        
        elif "hariom holo" in query:
            speak("Hari Om, Sir. I Am Ready And Good To Begin Helping!")

        elif "open mail" in query:
            webbrowser.open("https://mail.google.com/mail/u/0/")

        elif "scroll down" in query:
    # Scroll down the page
            pyautogui.scroll(500)  # Scroll down by 1 notch
            speak("Scrolling down")

        elif "scroll up" in query:
    # Scroll up the page
            pyautogui.scroll(-500)  # Scroll up by 1 notch
            speak("Scrolling up")

        elif "turn off eye tracking" in query:
            toggle_eye_tracking()

        elif "turn on eye tracking" in query:
            toggle_eye_tracking()

        elif eye_tracking_enabled:
            if "who is" in query:
                person = query.replace("who is", "").strip()
                searchWikipedia(person)

            elif "what is" in query:
                topic = query.replace("what is", "").strip()
                searchWikipedia(topic)

            elif "tell us about" in query or "tell me about" in query:
                searchWikipedia(query)

        elif "wikipedia" in query:
                from SearchNow import searchWikipedia

                searchWikipedia(query)

        elif 'open youtube' in query or 'youtube' in query:
            if 'open youtube' in query:
                query = query.replace("open", "").replace("youtube", "").strip()
            elif 'youtube' in query:
                query = query.replace("youtube", "").strip()
            if query:
                searchYoutube(query, play_video=False) 

        elif 'bye' in query:
            speak("feel free to talk to me again, Bye")
            exit()