# Emotion Detector Final Project

AI-powered web application built with Python, Flask, and Watson NLP. It
analyzes English text and reports scores for anger, disgust, fear, joy, and
sadness, along with the dominant emotion.

## Run the project

```bash
python3.11 -m pip install flask requests pylint
python3.11 test_emotion_detection.py
python3.11 server.py
```

Open `http://127.0.0.1:5000` in a browser.

## Rubric screenshots

1. For `6b_deployment_test.png`, start the server, open the home page, enter
   `I am glad this happened`, click **Analyze emotion**, and capture the page
   showing the formatted result.
2. For `7c_error_handling_interface.png`, erase the text (or enter spaces),
   click **Analyze emotion**, and capture the
   `Invalid input! Please enter some text to analyze.` message.

## Watson lab endpoint availability

The application uses the IBM Skills Network endpoint required by the rubric.
If that temporary lab endpoint is unavailable, the application returns the
specified invalid-text response instead of crashing. Unit tests simulate
valid Watson responses so they remain deterministic and do not depend on an
external lab service.
