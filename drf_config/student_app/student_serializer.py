from rest_framework import serializers

from .models import StudentModel


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model=StudentModel
        fields='__all__'

    def validate_name(self,value):
              data=StudentModel.objects.filter(name=value)
              if data.exists():
                  raise serializers.ValidationError("Student with this name already exists")
              return value
    def validate_phone(self,value):
        data=StudentModel.objects.filter(phone=value)
        if data.exists() :
            raise serializers.ValidationError("Student with this phone number already exists")
        if not value.startswith('+91'):
            raise serializers.ValidationError("start with +91")
        return value
