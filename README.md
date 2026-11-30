# Final project

Emotion Detector is a Flask application for the IBM Skills Network course.
It calls IBM Watson NLP EmotionPredict and displays the scores for anger,
disgust, fear, joy, and sadness, along with the dominant emotion.

## Run in the IBM Skills Network lab

```sh
python3 -m pip install -r requirements.txt
python3 server.py
```

Open the application on port 5000 and enter an English sentence. Blank input
shows `Invalid text! Please try again!`. Successful live predictions require
access to the Watson NLP endpoint from the lab environment.

## Unit tests and static code analysis

```sh
python3 -m unittest -v test_emotion_detection
python3 -m pip install pylint
python3 -m pylint --fail-under=10 server.py
```

The unit tests simulate Watson responses so they can run without lab access.
