"""Client for IBM Watson NLP EmotionPredict."""

import requests

URL = (
    "https://sn-watson-emotion.labs.skills.network"
    "/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
)
HEADERS = {
    "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock",
}
EMOTIONS = ("anger", "disgust", "fear", "joy", "sadness")


def emotion_detector(text_to_analyze):
    """Return Watson's five emotion scores and the highest scoring emotion."""
    if not text_to_analyze.strip():
        return dict.fromkeys((*EMOTIONS, "dominant_emotion"))

    response = requests.post(
        URL,
        json={"raw_document": {"text": text_to_analyze}},
        headers=HEADERS,
        timeout=10,
    )
    if response.status_code == 400:
        return dict.fromkeys((*EMOTIONS, "dominant_emotion"))

    response.raise_for_status()
    emotions = response.json()["emotionPredictions"][0]["emotion"]
    scores = {emotion: emotions[emotion] for emotion in EMOTIONS}
    dominant = max(scores, key=scores.__getitem__)
    return {**scores, "dominant_emotion": dominant}
