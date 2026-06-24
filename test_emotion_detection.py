"""Unit tests for the Emotion Detector package."""

import json
import unittest
from unittest.mock import Mock, patch

from EmotionDetection import emotion_detector


class TestEmotionDetector(unittest.TestCase):
    """Verify the dominant emotion returned for representative statements."""

    @staticmethod
    def _watson_response(dominant_emotion):
        """Build a simulated successful Watson NLP response."""
        scores = {
            "anger": 0.01,
            "disgust": 0.01,
            "fear": 0.01,
            "joy": 0.01,
            "sadness": 0.01,
        }
        scores[dominant_emotion] = 0.96
        response = Mock(status_code=200)
        response.text = json.dumps(
            {"emotionPredictions": [{"emotion": scores}]}
        )
        response.raise_for_status.return_value = None
        return response

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_joy(self, mock_post):
        """A glad statement should be classified as joy."""
        mock_post.return_value = self._watson_response("joy")
        self.assertEqual(
            emotion_detector("I am glad this happened")["dominant_emotion"],
            "joy",
        )

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_anger(self, mock_post):
        """A mad statement should be classified as anger."""
        mock_post.return_value = self._watson_response("anger")
        self.assertEqual(
            emotion_detector("I am really mad about this")["dominant_emotion"],
            "anger",
        )

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_disgust(self, mock_post):
        """A disgusted statement should be classified as disgust."""
        mock_post.return_value = self._watson_response("disgust")
        self.assertEqual(
            emotion_detector(
                "I feel disgusted just hearing about this"
            )["dominant_emotion"],
            "disgust",
        )

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_sadness(self, mock_post):
        """A sad statement should be classified as sadness."""
        mock_post.return_value = self._watson_response("sadness")
        self.assertEqual(
            emotion_detector("I am so sad about this")["dominant_emotion"],
            "sadness",
        )

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_fear(self, mock_post):
        """An afraid statement should be classified as fear."""
        mock_post.return_value = self._watson_response("fear")
        self.assertEqual(
            emotion_detector(
                "I am really afraid that this will happen"
            )["dominant_emotion"],
            "fear",
        )


if __name__ == "__main__":
    unittest.main()
