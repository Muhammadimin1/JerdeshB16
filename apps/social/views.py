from rest_framework import generics, permissions
from .models import SocialNetwork
from .serializers import SocialNetworkSerializer


class SocialNetworkListCreateView(generics.ListCreateAPIView):
    serializer_class = SocialNetworkSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return SocialNetwork.objects.filter(user=self.request.user)


class SocialNetworkDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = SocialNetworkSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return SocialNetwork.objects.filter(user=self.request.user)
