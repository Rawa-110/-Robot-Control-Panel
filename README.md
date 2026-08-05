# -Robot-Control-Panel

# 🤖 Robot Control Panel

## Description

This project is a robot control panel that allows the user to control a moving robot using:

- Web user interface
- Voice commands (Speech to Text)
- Manual movement buttons
- Database storage for commands

The system converts voice input into text, saves the command in a database, and sends movement instructions to the robot.

---

# Project Structure
Robot_Control_Panel/
│── index.html # User Interface
│── style.css # Interface Design
│── script.js # Frontend Control Logic
│── app.py # Flask Backend Server
│── database.py # Database Management
│── robot.db # SQLite Database
│── README.md # Project Documentation


---

# Features

✅ Robot movement control

- Forward
- Backward
- Left
- Right
- Stop

✅ Speech to Text control

✅ Save commands in database

✅ Command history support

✅ Web-based control panel

---

# Requirements

Install Python packages:

```bash

How to Run
1. Start the server

Open terminal:
python app.py

2. Open the Interface

Open:

index.html

in your browser.

Voice Commands Example

Move forward
Turn left
Turn right
Move backward
Stop

The system converts speech into text and saves it.

Database

The project uses SQLite.

Database name:

robot.db

Table:

commands

Example:

ID	Command
1	forward
2	left
3	stop
Robot Connection

The backend can be connected to:

Arduino
ESP32
Raspberry Pi
ROS Robot

Example:

Web Interface
      |
      |
 Flask Server
      |
      |
 Arduino / ESP32
      |
      |
 Motor Driver
      |
      |
 Robot Motors
Future Improvements
Add camera streaming
Add GPS location
Add obstacle avoidance
Add user login system
Add real-time robot status
Author

<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/4b4d55be-0767-47be-b8fd-2a53720f8d66" />


pip install SpeechRecognition
pip install pyaudio
