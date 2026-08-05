from flask import Flask, jsonify
from database import save_command

import speech_recognition as sr


app = Flask(__name__)


@app.route("/move/<command>")
def move(command):

    print("Robot:", command)

    save_command(command)

    return jsonify({
        "status":"ok",
        "command":command
    })



@app.route("/voice")
def voice():


    r = sr.Recognizer()


    with sr.Microphone() as source:

        audio = r.listen(source)


    try:

        text = r.recognize_google(audio, language="ar-SA")

        save_command(text)


        return jsonify({
            "command":text
        })


    except:

        return jsonify({
            "command":"لم أفهم"
        })



app.run(host="0.0.0.0", port=5000)