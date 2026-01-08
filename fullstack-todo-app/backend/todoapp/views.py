from django.http import HttpResponse
from rest_framework import viewsets, permissions
from .models import Todo
from .serializers import TodoSerializer

# -------------------------
# Home API (Test endpoint)
# -------------------------
def home(request):
    return HttpResponse("Welcome to the Todo App API!")

# -------------------------
# Todo API ViewSet
# -------------------------
class TodoViewSet(viewsets.ModelViewSet):
    queryset = Todo.objects.all()          # ✅ REQUIRED
    serializer_class = TodoSerializer
    permission_classes = [permissions.AllowAny]  # will change after login

    def perform_create(self, serializer):
        serializer.save()





