from django.shortcuts import render
from django.http import JsonResponse
from .models import Package
import joblib
import os
from django.conf import settings

# Load the AI model
model_path = os.path.join(settings.BASE_DIR, 'logistics_model.pkl')
try:
    ml_brain = joblib.load(model_path)
    print("✅ AI Brain loaded successfully!")
except Exception as e:
    ml_brain = None
    print(f"⚠️ AI Brain not found: {e}")

def home(request):
    return render(request, 'tracker/index.html')

from django.shortcuts import render
from django.http import JsonResponse
from .models import Package
# ... keep your other imports ...

def api_track_package(request, t_id):
    try:
        # We use .filter().first() to avoid crashing if there are duplicates
        pkg = Package.objects.filter(tracking_id=t_id).first()
        
        if not pkg:
            return JsonResponse({"error": "Package not found"}, status=404)

        # Ensure we use the exact field names from your Model
        return JsonResponse({
            "tracking_id": pkg.tracking_id,
            "status": pkg.current_status,
            "destination": pkg.destination,
            "risk": 15,  # Static test value to see if it works
            "reason": pkg.predicted_reason if hasattr(pkg, 'predicted_reason') else "On Schedule",
        })
    except Exception as e:
        # This will print the EXACT error in your terminal
        print(f"CRITICAL ERROR: {e}")
        return JsonResponse({"error": str(e)}, status=500)