from django.contrib.auth import authenticate
from django.db.models import Q
from rest_framework import viewsets, permissions
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view, permission_classes
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from .models import Ad
from .serializers import AdSerializer, UserSerializer

class IsOwnerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        # anyone can read; only the owner can change or delete
        return request.method in permissions.SAFE_METHODS or obj.owner == request.user

class AdViewSet(viewsets.ModelViewSet):  # gives GET, POST, PUT, PATCH, DELETE
    serializer_class = AdSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]

    def get_queryset(self):
        """Apply ?search= ?category= ?min_price= ?max_price= ?mine=true"""
        qs = Ad.objects.select_related("owner")
        p = self.request.query_params
        if self.action != "list":
            return qs
        if p.get("search"):
            s = p["search"]
            qs = qs.filter(Q(title__icontains=s) | Q(description__icontains=s) | Q(location__icontains=s))
        if p.get("category"):
            qs = qs.filter(category=p["category"])
        for key, lookup in (("min_price", "price__gte"), ("max_price", "price__lte")):
            if p.get(key):
                if not p[key].isdigit():
                    raise ValidationError({key: "Use a whole number."})
                qs = qs.filter(**{lookup: p[key]})
        if p.get("mine") == "true":
            qs = qs.filter(owner=self.request.user) if self.request.user.is_authenticated else qs.none()
        return qs

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)  # owner = logged-in user

def session(user):
    token, _ = Token.objects.get_or_create(user=user)
    return {"token": token.key, "user": UserSerializer(user).data}

@api_view(["POST"])
def register(request):
    s = UserSerializer(data=request.data)
    s.is_valid(raise_exception=True)
    return Response(session(s.save()), status=201)

@api_view(["POST"])
def login(request):
    user = authenticate(username=request.data.get("username"), password=request.data.get("password"))
    if not user:
        return Response({"detail": "Wrong username or password."}, status=400)
    return Response(session(user))

@api_view(["POST"])
@permission_classes([permissions.IsAuthenticated])
def logout(request):
    request.auth.delete()  # token stops working immediately
    return Response(status=204)

@api_view(["GET"])
@permission_classes([permissions.IsAuthenticated])
def me(request):
    return Response({**UserSerializer(request.user).data, "ad_count": request.user.ads.count()})
