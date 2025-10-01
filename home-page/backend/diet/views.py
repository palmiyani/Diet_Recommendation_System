from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import UserProfile, DietPlan
from diet.ml.ml_model import generate_diet_plan  # Import your ML model
import json
from django.contrib.auth.decorators import login_required

# @login_required
@api_view(['POST'])
def create_user_profile(request):
    data = request.data
    
    # Step 1: Create user profile
    user_profile = UserProfile.objects.create(
        name=data['name'],
        age=data['age'],
        weight=data['weight'],
        height=data['height'],
        activity_level=data['activity_level'],
        goal=data['goal'],
        dietary_preferences=data['dietary_preferences']
    )
    
    # Step 2: Generate diet plan using ML model
    plan = generate_diet_plan(user_profile)  # Call the ML model to generate the plan
    
    # Step 3: Save the generated diet plan
    diet_plan = DietPlan.objects.create(user=user_profile, plan=json.dumps(plan))
    
    return Response({
        "message": "Profile and diet plan created",
        "user_id": user_profile.id,
        "diet_plan": json.loads(diet_plan.plan)  # Return the generated diet plan
    })

# @login_required
@api_view(['GET'])
def get_diet_plan(request, user_id):
    try:
        user_profile = UserProfile.objects.get(id=user_id)
    except UserProfile.DoesNotExist:
        return Response({"error": "User not found"}, status=404)

    diet_plan = DietPlan.objects.filter(user=user_profile).first()
    
    if not diet_plan:
        # Generate diet plan if not exists
        plan = generate_diet_plan(user_profile)
        diet_plan = DietPlan.objects.create(user=user_profile, plan=json.dumps(plan))
    
    return Response(json.loads(diet_plan.plan))  # Return the diet plan