from .serializers import LeadSerializer
from rest_framework import viewsets

from .models import Lead

# Create your views here.

class LeadViewSet(viewsets.ModelViewSet):
    queryset = Lead.objects.all()
    serializer_class = LeadSerializer

