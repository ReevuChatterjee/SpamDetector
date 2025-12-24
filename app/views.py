import json
import os
import pickle

from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings


def home(request):
    return render(request, 'index.html')


# Load model once
MODEL_PATH = os.path.join(settings.BASE_DIR, 'app', 'model', 'spam_detector.pkl')

with open(MODEL_PATH, 'rb') as f:
    model = pickle.load(f)


@csrf_exempt
def predict_spam(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            text = data.get("text")

            if not text:
                return JsonResponse({"error": "No text provided"}, status=400)

            pred = model.predict([text])[0]
            result = "Spam" if pred == 1 else "Not Spam"

            return JsonResponse({"prediction": result})

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)

    return JsonResponse({"error": "Invalid request"}, status=405)
