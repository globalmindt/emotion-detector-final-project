"""Send text to Watson NLP and return its emotion scores."""

import json

import requests

EMOTION_URL = (
    "https://sn-watson-emotion.labs.skills.network/v1/"
    "watson.runtime.nlp.v1/NlpService/EmotionPredict"
)
EMOTION_HEADERS = {
    "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
}
EMPTY_RESULT = {
    "anger": None,
    "disgust": None,
    "fear": None,
    "joy": None,
    "sadness": None,
    "dominant_emotion": None,
}


def emotion_detector(text_to_analyse):
    """Return emotion scores and the dominant emotion for the supplied text."""
    if not isinstance(text_to_analyse, str) or not text_to_analyse.strip():
        return EMPTY_RESULT.copy()

    try:
        response = requests.post(
            EMOTION_URL,
            headers=EMOTION_HEADERS,
            json={"raw_document": {"text": text_to_analyse}},
            timeout=30,
        )
    except requests.RequestException:
        return EMPTY_RESULT.copy()

    if response.status_code == 400:
        return EMPTY_RESULT.copy()

    try:
        response.raise_for_status()
        formatted_response = json.loads(response.text)
        emotion_scores = formatted_response["emotionPredictions"][0]["emotion"]
    except (requests.RequestException, json.JSONDecodeError, KeyError, IndexError):
        return EMPTY_RESULT.copy()

    try:
        scores = {
            emotion: emotion_scores[emotion]
            for emotion in ("anger", "disgust", "fear", "joy", "sadness")
        }
    except (KeyError, TypeError):
        return EMPTY_RESULT.copy()
    scores["dominant_emotion"] = max(scores, key=scores.get)
    return scores
