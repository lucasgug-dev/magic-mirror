## ⚠️ Disclaimer
This was one of our **very first real projects**, created when we were still students at HTL and had only basic programming knowledge.  
The implementation reflects the level of experience we had at that time.  
All original documentation, comments and structure are in **German**, because the diploma project was written entirely in German.

For a complete overview of the project, please refer to the file Gugerbauer_Mumelter.pdf.
---

# 🇬🇧 Smart Mirror – Raspberry-Pi Based Interactive Mirror

## Overview
This project is an interactive **Smart Mirror** built as part of our diploma thesis at HTL Anichstraße.  
It runs on a Raspberry Pi and combines **facial recognition**, **gesture control**, and multiple information modules to turn a mirror into a personalized information dashboard.

The system displays:
- Time & date  
- Weather forecast  
- News (RSS)  
- Google Calendar events  
- Personalized greeting  
- Modular UI components

---

## 🔧 Features
- **Face recognition** using `face_recognition` + OpenCV  
- **Gesture recognition** using a custom CNN model (cvzone + TensorFlow/Keras)  
- **News module** (RSS feed parsing)  
- **Weather module** (OpenWeatherMap)  
- **Google Calendar API integration**  
- **Tkinter UI** for layout and display  
- **Automatic login through facial recognition**  
- **Threaded architecture** for parallel modules  

---

## 🛠️ Tech Stack
- **Python**  
- Tkinter  
- OpenCV  
- face_recognition  
- cvzone  
- Google API Python Client  
- Feedparser  
- Requests  

---

## ⚙️ Hardware
- Raspberry Pi 4B  
- Pi Camera Rev 2.0  
- 27" display panel  
- Two-way mirror glass  
- Custom metal frame & housing  
- RGB LED strip controlled via GPIO

---

# 🇩🇪 Smart Mirror – Spiegel mit Raspberry-Pi und Benutzererkennung

## Überblick
Dieses Projekt ist ein interaktiver **Magic Mirror**, der im Rahmen unserer Diplomarbeit an der HTL Anichstraße entstanden ist.  
Der Spiegel zeigt personalisierte Informationen an und nutzt **Gesichtserkennung** sowie **Gestenerkennung**, um Benutzer automatisch zu identifizieren und ohne Touchscreen zu steuern.

Angezeigte Informationen:
- Uhrzeit & Datum  
- Wettervorhersage  
- Nachrichten (RSS)  
- Google-Kalender-Termine  
- Begrüßung abhängig von Tageszeit und Benutzer  
- Modulare Darstellung

---

## 🔧 Funktionen
- **Gesichtserkennung** mit `face_recognition` + OpenCV  
- **Gestenerkennung** mit eigenem CNN-Modell  
- **News-Modul** über RSS-Feeds  
- **Wetter-Modul** (OpenWeatherMap API)  
- **Google-Kalender-Integration**  
- **Benutzeranmeldung über Gesichtserkennung**  
- **Tkinter-UI** für Darstellung  
- Multithreading für parallele Module

---

## 🛠️ Technologien
- **Python**  
- Tkinter  
- OpenCV  
- face_recognition  
- cvzone / Keras  
- Google Calendar API  
- Feedparser  
- Requests  

---

## ⚙️ Hardware
- Raspberry Pi 4B  
- Raspberry Pi Kamera Rev 2.0  
- 27"-Monitor  
- Zwei-Wege-Glas / Spionspiegel  
- Selbstgebauter Metallrahmen  
- RGB-LED-Streifen (GPIO)

---
