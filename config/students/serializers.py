from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):

    # custom validation
    def validate_age(self, value):
        if value < 18:
            raise serializers.ValidationError("Age must be 18+")
        return value

    class Meta:
        model = Student
        fields = "__all__"
