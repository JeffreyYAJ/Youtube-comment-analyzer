from flask import Flask, jsonify, request
from services.analysis_service import analyze_video

app = Flask(__name__)

@app.route("/analyze", methods=["GET"])
def analyze():
    video_id = request.args.get("video_id")

    if not video_id:
        return jsonify({"error": "video_id is required"}), 400

    result = analyze_video("gBuTIrEG87s")
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
