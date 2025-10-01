# views.py
from django.contrib.auth.decorators import login_required

from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import ContactSubmission
from .serializers import ContactSubmissionSerializer

# @login_required
@api_view(['POST'])
def submit_contact_form(request):
    serializer = ContactSubmissionSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Contact form submitted successfully"}, status=201)
    
    return Response({"message": "Login Required"}, status=400)