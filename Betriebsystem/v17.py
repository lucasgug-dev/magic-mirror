from __future__ import print_function #Imports the print function for Python 2
from datetime import date #Returns the current date and time
import time #Imports time
import feedparser #Parses the RSS feed
import json #Imports the JSON module
from time import sleep #Imports the sleep function
import os #Imports the operating system
import os.path #Imports the path to the operating system
from dotenv import load_dotenv
load_dotenv()
import datetime #Imports the date and time
import tkinter as tk #Imports the tkinter module
from tkinter import * #Imports the tkinter module
import requests #Imports the requests module
from PIL import Image, ImageTk #Imports the image and imageTk modules
from io import BytesIO #Imports the bytesIO module
from datetime import timedelta #Imports the timedelta modu  le
import pytz #Imports the pytz module
import threading #Imports the threading module
from google.auth.transport.requests import Request #Imports the request function
from google.oauth2.credentials import Credentials #Imports the credentials function
from google_auth_oauthlib.flow import InstalledAppFlow #Imports the installed app flow function
from googleapiclient.discovery import build #Imports the build function
from googleapiclient.errors import HttpError #Imports the http error function
import cv2
import numpy as np
import face_recognition
from cvzone.HandTrackingModule import HandDetector
from cvzone.ClassificationModule import Classifier
import math
import sys
##################################################################################################################################################################
                                                                     #Variablen#
##################################################################################################################################################################
timezone = pytz.timezone("Europe/Berlin") #Sets the timezone to Berlin
name = ""
root = ""
newstitle = ""
source = ""
Label_middle = ""

#Definition of variables
decrypt = list()
global iteration
global timecount
global repull
#global sleep   
iteration = 0
timecount = 0
event_ids = []
repull = 0
sleep = 0
frequency = [] # value at start
next_index = 0 # value at start
thumpb_down_required = 5
thumpb_down_count = 0
Abmelden = False

# Load sensitive configuration from environment (no secrets in source)
OPENWEATHER_API_KEY = os.environ.get('OPENWEATHER_API_KEY')
OPENWEATHER_LOCATION = os.environ.get('OPENWEATHER_LOCATION', 'Innsbruck,Austria')
RSS_FEED_URL = os.environ.get('RSS_FEED_URL')
GOOGLE_CREDENTIALS_FILE = os.environ.get('GOOGLE_CREDENTIALS_FILE', 'credentials.json')
GOOGLE_TOKEN_FILE = os.environ.get('GOOGLE_TOKEN_FILE', 'token.json')

# Anzahl der Erkennungen, die erforderlich sind, um sich anzumelden
NUM_RECOGNITIONS_REQUIRED = 5

# Variable, die die Anzahl der erkannten Gesichter zählt
num_recognitions = 0

# Variable, die anzeigt, ob jemand angemeldet ist oder nicht
is_authenticated = False

# Lock-Objekt, um sicherzustellen, dass die Variablen num_recognitions und is_authenticated atomar aktualisiert werden
lock = threading.Lock()

##################################################################################################################################################################
def restart_program():
    python = sys.executable
    os.execl(python, python, * sys.argv)
##################################################################################################################################################################
                                          #Main#
##################################################################################################################################################################

def main():
    global root, time_label
    time_label = tk.Label(root, font=('Helvetica', 60), fg='white', bg='black')
    time_label.pack(side='top')
    time_label.place(x=10, y=10)  # Hier können Sie die genauen Pixelkoordinaten angeben

    Datum()
    update_time()
    #Set the window to fullscreen
    root.attributes("-fullscreen", True)
    # Set the background color to black
    root.configure(background='black')
    

    
    
    
    
def update_time():
    current_time = time.strftime('%H:%M:%S')
    time_label.config(text=current_time)
    time_label.after(1000, update_time)
##################################################################################################################################################################
                                                                   #Module#
##################################################################################################################################################################
def Module():
    global is_authenticated, Abmelden, root, newstitle, source, Label_middle, clock_frame, clock_frame2
    print("You are logged in.")
    #This creates the news title and source at the bottom of the screen
    newstitle = tk.Label(root, font = ('caviar dreams', 70), bg='black', fg='white')
    newstitle.pack(side=BOTTOM, anchor=W, fill=X)
    source = tk.Label(root, font = ('caviar dreams', 20), bg='black', fg='white')
    source.pack(side=BOTTOM, anchor=W, fill=X)

    #This creates a label in the middle of the screen  | This is the code for the Mitte begrüßung
    Label_middle = tk.Label(root,font = ('', 40), bg='black', fg='white')
    Label_middle.place(rely = 0.5, anchor = 'center',relx = 0.5, relwidth = 0.5, relheight = 0.5)

    # This is the main program loop
    get_weather() # This gets the weather
    newsheader() # This displays the title of the news feed on the screen
    display_next_item() # <- start displaying the next item
    daily_parts() # This displays the next item on the Daily Parts
    #Alter() # This displays the next item on the Alter
    #Datum() # This displays the next item on the Datum
    tick() # This displays the time
    tickk() # This displays the date
    tock() # This displays the temperature
    get_calendar_events()
    Gestiken_Erkennung()
   
        
        

############################################################################################################################################################################################
                                                                #Betriebssystem
############################################################################################################################################################################################
# If modifying these scopes, delete the file token.json.
SCOPES = ['https://www.googleapis.com/auth/calendar.readonly']
def get_calendar_events():
 
    print("Test")
    
    global event_ids, root, Label_middle, Abmelden, is_authenticated, num_recognitions, lock, repull, sleep
    
    # Richten Sie Anmeldeinformationen für die Google Kalender-API ein und erhalten Sie Ereignisse
    creds = None
    # The file token.json stores the user's access and refresh tokens, and is
    if os.path.exists(GOOGLE_TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(GOOGLE_TOKEN_FILE, SCOPES)
    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                GOOGLE_CREDENTIALS_FILE, SCOPES)
            creds = flow.run_local_server(port=0)
        # Save the credentials for the next run
        with open(GOOGLE_TOKEN_FILE, 'w') as token:
            token.write(creds.to_json())

    try:
        service = build('calendar', 'v3', credentials=creds)

        # Call the Calendar API
        now = datetime.datetime.utcnow().isoformat() + 'Z'  # 'Z' indicates UTC time
        events_result = service.events().list(calendarId='primary', timeMin=now,
                                            maxResults=10, singleEvents=True,
                                            orderBy='startTime').execute()
        events = events_result.get('items', [])

        if events:
            # Create a label for each event and pack it into the root window
            
            for event in events:
                start = event['start'].get('dateTime', event['start'].get('date'))
                
                start_date = None
                start_time = None
                end_time = None
                event_id = event['id']
                if event['id'] not in event_ids:
                    event_ids.append(event['id'])
                    print(event['summary'])
                    if 'dateTime' in event['start']:
                        start_date = datetime.datetime.fromisoformat(start).strftime("%Y-%m-%d")
                        start_time = datetime.datetime.fromisoformat(start).astimezone(timezone).strftime("%H:%M")
                        end_time = datetime.datetime.fromisoformat(event['end'].get('dateTime', event['end'].get('date'))).astimezone(timezone).strftime("%H:%M")
                    else:
                        start_date = start
                        end_time = "All Day"

                    event_text = f"{start_date} {start_time} - {end_time}: {event['summary']}"
                    event_label = tk.Label(root, text=event_text, font=('caviar dreams', 20), bg='black', fg='white')
                    event_label.pack(side=tk.TOP, anchor=tk.W, fill=tk.Y)
            

    except Exception as e:
        print(e)
############################################################################################################################################################################################
def tick(time1=''):
    try: #start of try
        time2 = time.strftime("%H") #get current hour
        if time2 != time1: #if the hour has changed
            time1 = time2 #update the hour
            clock_frame.config(text=time2) #update the clock
        clock_frame.after(200, tick) #update every 200ms
    except: #start of except
        pass #pass on errors
############################################################################################################################################################################################
def tickk(time3=''):
    try:
        # This is where you get the time
        time4 = time.strftime(":%M:%S")
        # This is where you compare the time to the previous time
        if time4 != time3:
            # If the time is different from the previous time, update the time variable
            time3 = time4
            # Update the time on the clock
            clock_frame2.config(text=time4)
        # This is where you call the tickk() function again
        clock_frame2.after(200, tickk)
    except:
        pass
############################################################################################################################################################################################
#This function waits for a certain amount of 'tocks' and then initiates 'newsheader' -function
def tock():
    # 1. Initialize global variables
    global timecount
    global repull
    global sleep
    global decrypt
    # 2. Set a timer that calls this function every 3 seconds
    newstitle.after(3000, tock)
    # 3. If timecount is less than 60, add 1 to it
    if timecount < 60:
        timecount +=1
    # 4. Else, set timecount to 0 and run newsheader()
    else:
        timecount = 0
        newsheader()
    # 5. If repull is less than 200, add 1 to it
    if repull < 200:
        repull +=1
    # 6. If sleep is less than 800, add 1 to it
    if sleep < 800:
        sleep+=1
    # 7. Else, set sleep to 0
    else:
        sleep = 0
############################################################################################################################################################################################
def get_weather():
    global root
    # Use environment-configured OpenWeather key and location
    if not OPENWEATHER_API_KEY:
        print("OpenWeather API key not set. Skipping weather fetch.")
        return
    url = f'http://api.openweathermap.org/data/2.5/forecast?q={OPENWEATHER_LOCATION}&appid={OPENWEATHER_API_KEY}'
    response = requests.get(url)
    weather = json.loads(response.text)

    # current date
    now = datetime.datetime.now()

    # list to store the next 5 days
    days = []

    # loop to get the next 5 days
    for i in range(5):
        # add one day to the current date
        day = now + timedelta(days=i)
        # format the date to only show the day of the week
        days.append(day.strftime("%A"))

    for i in range(5):
       # This code is to get the date of the weather forecast for the next 5 days
        date = weather['list'][i*8]['dt_txt'].split(' ')[0]
        # This code is to get the temperature of the weather forecast for the next 5 days
        temp = round((weather['list'][i*8]['main']['temp'] - 273.15) , 1)
        # This code is to get the humidity of the weather forecast for the next 5 days
        humidity = weather['list'][i*8]['main']['humidity']
        # This code is to get the icon of the weather forecast for the next 5 days
        icon = weather['list'][i*8]['weather'][0]['icon']
        # This code is to get the description of the weather forecast for the next 5 days
        description = weather['list'][i*8]['weather'][0]['description']

        img_url = f'http://openweathermap.org/img/wn/{icon}@2x.png'
        image = Image.open(requests.get(img_url, stream=True).raw)
        image = image.resize((60, 60), Image.ANTIALIAS)
        image = ImageTk.PhotoImage(image)

        # Create a frame 
        frame = tk.Frame(root, bg='black')
        frame.pack(side=tk.TOP, anchor=tk.E, fill=tk.Y)
        

        # create a label with the image
        label = tk.Label(frame, image=image, bg='black')
        # keep a reference of the image so it is not garbage collected
        label.image = image
        # pack the label with padding
        label.pack(pady=10, padx=10)

        # This will create a label that will have the text in the first line
        label = tk.Label(frame, text=f'{days[i]}\n{date}\nTemperature: {temp}°C\nHumidity: {humidity}%\n{description}', font=('Helvetica', 12), bg='black', fg='white')
        # This will pack the label
        label.pack()
############################################################################################################################################################################################
def daily_parts():
    global Label_middle, name
    current_hour = int(time.strftime("%H"))
    
    #place if time is between 12:00 and 18:00
    if current_hour >= 13 and current_hour < 18:
        Label_middle.config(text=f'Guten Tag, {name}')
    #place if time is between 12:00 and 13:00
    elif current_hour >= 12 and current_hour < 13:
        Label_middle.config(text=f'Guten Mittag, {name}')
    #place if time is between 18:00 and 00:00
    elif current_hour >= 18 and current_hour < 24:
        Label_middle.config(text=f'Guten Abend, {name}')
    #place if time is between 00:00 and 12:00
    elif current_hour >= 0 and current_hour < 12:
        Label_middle.config(text=f'Guten Morgen, {name}')
################################################################Datum##################################################################################################################################
def Datum():
   # Set today's date as a variable and format it
    aktuellesDatum = date.today()
    heute = date.today()
    heute_umf = heute.strftime("%a, %d %B") 
    # Create a Label widget with today's date and set its position
    Label_Datum = tk.Label(root, text=heute_umf, font = ('Helvetica', 20), bg='black', fg='white')
    Label_Datum.place(y = 100, x=250, anchor = 'ne')
############################################################################################################################################################################################
#This function iterates over the news headlines. Iteration is the news number, 'itemlist' brings out only the title.
def newsheader():
        # takes in the news feed and creates a list of the news titles
    if not RSS_FEED_URL:
        print("RSS feed URL not configured. Skipping news header.")
        return
    url = RSS_FEED_URL
    d = feedparser.parse(url)
    news = list()

    # Iterates through each entry in the feed and appends the title to the news list
    for i, entry in enumerate(d.entries, 1):
        p = entry.published_parsed
        sortkey = "%04d%02d%02d%02d%02d%02d" % (p.tm_year, p.tm_mon, p.tm_mday, p.tm_hour, p.tm_min, p.tm_sec)

        tmp = {
            "title": entry.title,
            "sortkey": sortkey
            }

        news.append(tmp)

    # Sorts the news list based on the sortkey
    news = sorted(news, key=lambda x: x['sortkey'])

    # Creates a dictionary for the news titles
    myDict = {}

    # Iterates through the news list and adds the title to the dictionary
    for d in news:
        c = d['title']
        myDict[c] = myDict.get(c,0)+1

    # Creates a global variable with the news titles
    global frequency
    frequency = list(myDict.keys())

def display_next_item():
        global frequency
        global next_index

        # increment next_index
        next_index += 1
        # if next_index is greater than or equal to the length of the frequency list
        if next_index >= len(frequency):
            # reset next_index to 0
            next_index = 0

        # set the text of the label to the value of the next index in the frequency list
        source.config(text=str(frequency[next_index]))

        # call the display_next_item function after 3 seconds
        root.after(3000, display_next_item)
##################################################################################################################################################################
def face_recognition_loop():
    global num_recognitions, is_authenticated, name
    
    Path = 'Gesichtserkennung_neu/Gesichter'
    images = []
    classNames = []
    myList = os.listdir(Path)
    print(myList)

    for cls in myList:
        currentImage = cv2.imread(f'{Path}/{cls}')
        images.append(currentImage)
        classNames.append(os.path.splitext(cls)[0])
    print(classNames)

    def findEncodings(images):
        encodeList = []
        for img in images:
            img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            encode = face_recognition.face_encodings(img)[0]
            encodeList.append(encode)
        return encodeList

    encodeListKnown = findEncodings(images)
    print('Encoding Complete')

    cap = cv2.VideoCapture(0)

    while True:
        success, img = cap.read()
        imgSmall = cv2.resize(img, (0, 0), None, 0.25, 0.25)
        imgSmall = cv2.cvtColor(imgSmall, cv2.COLOR_BGR2RGB)
        
        faceCurrentFrame = face_recognition.face_locations(imgSmall)
        encodesCurrentFrame = face_recognition.face_encodings(imgSmall, faceCurrentFrame)
        
        count = 0
        
        for encodeFace, faceLocation in zip(encodesCurrentFrame, faceCurrentFrame):
            matches = face_recognition.compare_faces(encodeListKnown, encodeFace)
            faceDistance = face_recognition.face_distance(encodeListKnown, encodeFace)
            # print(faceDistance)
            matchIndex = np.argmin(faceDistance)
            
            if matches[matchIndex]:
                name = classNames[matchIndex]
                print (matchIndex)
                
                print(name)
                y1, x2, y2, x1 = faceLocation
                y1, x2, y2, x1 = y1*4, x2*4, y2*4, x1*4
                cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.rectangle(img, (x1, y2-35), (x2, y2), (0, 255, 0), cv2.FILLED)
                cv2.putText(img, name, (x1+6, y2-6), cv2.FONT_HERSHEY_COMPLEX, 1, (255, 255, 255), 2)
                on_recognition()
                
                
        cv2.imshow('Webcam', img)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

        # Wenn jemand angemeldet ist, stoppen Sie die Schleife
        if is_authenticated:
            break
    
    # Kamera freigeben und Fenster schließen
    cap.release()
    cv2.destroyAllWindows()
############################################################################################################################################################################################
                                                                            #def on_recognition():
############################################################################################################################################################################################
def on_recognition():
    global num_recognitions, is_authenticated, Main_start

    with lock:
        num_recognitions += 1

        if num_recognitions >= NUM_RECOGNITIONS_REQUIRED:
            is_authenticated = True
            num_recognitions = 0
            Module()
            # Hier können weitere Aktionen ausgeführt werden, wenn jemand angemeldet ist, z.B. andere Funktionen aufrufen
            print("Angemeldet!")  
############################################################################################################################################################################################
                                                                            #Gestikenerkennung#
############################################################################################################################################################################################             
def Gestiken_Erkennung():
    global Gesichtserkennung_labels, thumpb_down_required, thumpb_down_count
    cap = cv2.VideoCapture(0)
    detector = HandDetector(maxHands=1)
    classifier = Classifier(r"Gestiken_Erkennung\Model\keras_model.h5", r"Gestiken_Erkennung\Model\labels.txt")

    offset = 20
    imgSize = 300

    folder = "Data/C"
    counter = 0

    Gesichtserkennung_labels = ["Daumen_Hoch", "Daumen_Runter", "Daumen+Kleiner_Finger", "L", "Mittelfinger", "O", "OK", "Peace",  "Rock", "W"]

    threshold = 0.5  # confidence threshold for pose recognition

    while True:
        
        success, img = cap.read()
        imgOutput = img.copy()
        hands, img = detector.findHands(img)
        if hands:
            hand = hands[0]
            x, y, w, h = hand['bbox']

            imgWhite = np.ones((imgSize, imgSize, 3), np.uint8) * 255
            imgCrop = img[y - offset:y + h + offset, x - offset:x + w + offset]

            imgCropShape = imgCrop.shape

            aspectRatio = h / w

            if aspectRatio > 1:
                k = imgSize / h
                wCal = math.ceil(k * w)
                try:
                    imgResize = cv2.resize(imgCrop, (wCal, imgSize))
                except cv2.error as error:
                    print(error,)
                    continue
                imgResizeShape = imgResize.shape
                wGap = math.ceil((imgSize - wCal) / 2)
                imgResize = imgResize[:, :300, :]
                imgWhite[:, wGap:wCal + wGap] = imgResize
                prediction, index = classifier.getPrediction(imgWhite, draw=False)
                confidence = prediction[index]

            else:
                k = imgSize / w
                hCal = math.ceil(k * h)
                try:
                    imgResize = cv2.resize(imgCrop, (imgSize, hCal))
                except cv2.error as error:
                    print(error,)
                    continue
                imgResizeShape = imgResize.shape
                hGap = math.ceil((imgSize - hCal) / 2)
                imgResize = imgResize[:, :300, :]
                imgWhite[hGap:hCal + hGap, :] = imgResize
                prediction, index = classifier.getPrediction(imgWhite, draw=False)
                confidence = prediction[index]

            if confidence > threshold:
                cv2.rectangle(imgOutput, (x - offset, y - offset-50),
                            (x - offset+90, y - offset-50+50), (0, 255, 0), cv2.FILLED)
            else:
                cv2.rectangle(imgOutput, (x - offset, y - offset-50),
                            (x - offset+90, y - offset-50+50), (0, 0, 255), cv2.FILLED)
            cv2.putText(imgOutput, Gesichtserkennung_labels[index], (x, y -26), cv2.FONT_HERSHEY_COMPLEX, 1.7, (255, 255, 255), 2)
            cv2.rectangle(imgOutput, (x-offset, y-offset),
                        (x + w+offset, y + h+offset), (255, 0, 255), 4)
            if Gesichtserkennung_labels[index] == "Daumen_Runter":
                #thumpb_down_count eins hoch zählen
                thumpb_down_count += 1
                print(thumpb_down_count)
                if thumpb_down_count >= 10:
                    restart_program()
                    break
    
            """cv2.imshow("ImageCrop", imgCrop)
            cv2.imshow("ImageWhite", imgWhite)

        cv2.imshow("Image", imgOutput)
        
        if cv2.waitKey(1) == ord('q'):
            break
        
    cap.release()
    cv2.destroyAllWindows()"""
############################################################################################################################################################################################
if __name__ == "__main__":
    root = tk.Tk()
    root.title("Smart Mirror")
    
    main()
    face_recognition.t = threading.Thread(target=face_recognition_loop)
    face_recognition.t.start()

    
    root.mainloop()

    

    
    
    