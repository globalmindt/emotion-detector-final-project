"""Flask server for the Emotion Detector web application."""

from flask import Flask, render_template, request

from EmotionDetection import emotion_detector

app = Flask("Emotion Detector")


@app.route("/emotionDetector")
def detect_emotion():
    """Analyze text supplied through the textToAnalyze query parameter."""
    text_to_analyze = request.args.get("textToAnalyze", "")
    if not text_to_analyze.strip():
        return "Invalid input! Please enter some text to analyze."

    response = emotion_detector(text_to_analyze)
    if response["dominant_emotion"] is None:
        return "Invalid text! Please try again."

    return (
        "For the given statement, the system response is "
        f"'{response['dominant_emotion']}'. The emotion scores are "
        f"anger: {response['anger']}, disgust: {response['disgust']}, "
        f"fear: {response['fear']}, joy: {response['joy']} and "
        f"sadness: {response['sadness']}."
    )


@app.route("/")
def render_index_page():
    """Render the Emotion Detector home page."""
    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
