# Serializers convert model objects <-> JSON and validate input
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from .models import Ad

class AdSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source="owner.username")  # client cannot fake the owner

    class Meta:
        model = Ad
        fields = "__all__"

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Price must be more than 0.")
        return value

    def validate_image(self, file):
        if file.size > 2 * 1024 * 1024:
            raise serializers.ValidationError("Image must be 2 MB or smaller.")
        return file

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)  # never sent back

    class Meta:
        model = User
        fields = ["id", "username", "email", "password"]

    def validate_password(self, value):
        validate_password(value)
        return value

    def create(self, data):
        return User.objects.create_user(**data)  # hashes the password
