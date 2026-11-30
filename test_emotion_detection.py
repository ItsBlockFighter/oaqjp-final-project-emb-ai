"""Unit tests for Watson response handling without network access."""

import unittest
from unittest.mock import patch

from EmotionDetection import emotion_detector


class TestEmotionDetector(unittest.TestCase):
    """Verify score parsing, dominant emotion selection and invalid input."""

    def check_dominant_emotion(self, text, expected):
        """Pass a simulated Watson response through the application."""
        scores = dict.fromkeys(("anger", "disgust", "fear", "joy", "sadness"), 0.05)
        scores[expected] = 0.9
        with patch("EmotionDetection.emotion_detection.requests.post") as post:
            post.return_value.status_code = 200
            post.return_value.json.return_value = {
                "emotionPredictions": [{"emotion": scores}]
            }
            self.assertEqual(
                emotion_detector(text), {**scores, "dominant_emotion": expected}
            )
            self.assertEqual(post.call_args.kwargs["json"], {"raw_document": {"text": text}})

    def test_joy(self):
        self.check_dominant_emotion("I am glad this happened", "joy")

    def test_anger(self):
        self.check_dominant_emotion("I am really mad about this", "anger")

    def test_disgust(self):
        self.check_dominant_emotion("I feel disgusted just hearing about this", "disgust")

    def test_sadness(self):
        self.check_dominant_emotion("I am so sad about this", "sadness")

    def test_fear(self):
        self.check_dominant_emotion("I am really afraid that this will happen", "fear")

    def test_blank_text(self):
        with patch("EmotionDetection.emotion_detection.requests.post") as post:
            result = emotion_detector("   ")
            post.assert_not_called()
        self.assertEqual(len(result), 6)
        self.assertTrue(all(value is None for value in result.values()))

    def test_watson_bad_request(self):
        with patch("EmotionDetection.emotion_detection.requests.post") as post:
            post.return_value.status_code = 400
            result = emotion_detector("Rejected input")
            post.return_value.json.assert_not_called()
        self.assertEqual(len(result), 6)
        self.assertTrue(all(value is None for value in result.values()))


if __name__ == "__main__":
    unittest.main()
