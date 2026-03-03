from flask import Blueprint, render_template, request, jsonify, session, redirect
import os
from models.database import meetings_collection
from models.speech_model import transcribe_audio
from config import Config

meeting = Blueprint("meeting", __name__)

@meeting.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/login")

    meetings = meetings_collection.find({"user": session["user"]})
    return render_template("dashboard.html", meetings=meetings)


@meeting.route("/history")
def history():
    if "user" not in session:
        return redirect("/login")

    meetings = meetings_collection.find({"user": session["user"]})
    return render_template("history.html", meetings=meetings)


@meeting.route("/meeting")
def meeting_page():
    if "user" not in session:
        return redirect("/login")
    return render_template("meeting.html")


@meeting.route("/upload", methods=["POST"])
def upload_audio():
    if "user" not in session:
        return jsonify({"text": "User not logged in"}), 401

    if "audio" not in request.files:
        return jsonify({"text": "No audio received"}), 400

    audio = request.files["audio"]

    # Save as WEBM (correct format)
    file_path = os.path.join(Config.UPLOAD_FOLDER, "recorded.webm")
    audio.save(file_path)

    try:
        transcript = transcribe_audio(file_path)
    except Exception as e:
        print("Transcription error:", e)
        return jsonify({"text": "Transcription failed"}), 500

    meetings_collection.insert_one({
        "user": session["user"],
        "transcript": transcript
    })

    return jsonify({"text": transcript})