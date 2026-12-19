import requests
import json

def emotion_detector(text_to_analyze):
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    myobj = { "raw_document": { "text": text_to_analyze } }
    response = requests.post(url, json = myobj, headers=header)

    if response.status_code == 400:
        return {
                'anger': None,
                'disgust': None,
                'fear': None,
                'joy': None,
                'sadness': None,
                'dominant_emotion': None
                }

    formatted_response = json.loads(response.text)
    
    formatted_response = formatted_response['emotionPredictions'][0]['emotion']

    anger_score = {'anger': formatted_response['anger']}
    disgust_score = {'disgust': formatted_response['disgust']}
    fear_score = {'fear': formatted_response['fear']}
    joy_score = {'joy': formatted_response['joy']}
    sadness_score = {'sadness': formatted_response['sadness']}

    emotions = [anger_score, disgust_score, fear_score, joy_score, sadness_score]

    dominant_emotion = anger_score
    for emotion in emotions:
        if dominant_emotion[list(dominant_emotion.keys())[0]] < emotion[list(emotion.keys())[0]]:
            dominant_emotion = emotion

    return {
        'anger': anger_score['anger'],
        'disgust': disgust_score['disgust'],
        'fear': fear_score['fear'],
        'joy': joy_score['joy'],
        'sadness': sadness_score['sadness'],
        'dominant_emotion': list(dominant_emotion.keys())[0]
        }