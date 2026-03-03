from flask import Blueprint, render_template, jsonify
from models.database import meetings_collection
from models.summarizer_model import generate_summary
from bson import ObjectId

summary = Blueprint("summary", __name__)

@summary.route("/summary/<meeting_id>")
def view_summary(meeting_id):
    meeting = meetings_collection.find_one({"_id": ObjectId(meeting_id)})

    return render_template(
        "summary.html",
        transcript=meeting.get("transcript", ""),
        summary=meeting.get("summary", ""),
        meeting_id=meeting_id
    )
    