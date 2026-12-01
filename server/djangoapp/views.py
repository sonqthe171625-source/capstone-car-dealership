import json
from django.contrib.auth import authenticate, login, logout
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt


@csrf_exempt
def login_user(request):
    if request.method != "POST":
        return JsonResponse({"status": "Method not allowed"}, status=405)
    try:
        data = json.loads(request.body.decode("utf-8")) if request.body else {}
    except Exception:
        data = {}
    username = data.get("userName") or data.get("username") or request.POST.get("username")
    password = data.get("password") or request.POST.get("password")
    user = authenticate(username=username, password=password)
    if user is not None:
        login(request, user)
        return JsonResponse({"userName": username, "status": "Authenticated"})
    return JsonResponse({"userName": username, "status": "Failed"}, status=401)


@csrf_exempt
def logout_request(request):
    logout(request)
    return JsonResponse({"userName": ""})


def get_dealer_reviews(request, dealer_id):
    sample_reviews = [
        {
            "id": 1,
            "name": "Test Reviewer",
            "dealership": dealer_id,
            "review": "Great dealership and smooth car buying experience.",
            "purchase": True,
            "purchase_date": "2025-11-15",
            "car_make": "Toyota",
            "car_model": "Camry",
            "car_year": 2024,
        }
    ]
    return JsonResponse({"status": 200, "dealer_id": dealer_id, "reviews": sample_reviews})
