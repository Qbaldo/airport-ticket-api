from django.contrib.auth.models import User, Group
from django.db import transaction
from rest_framework.serializers import ModelSerializer, ValidationError
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as DjangoValidationError


class RegistrationSerializer(ModelSerializer):
    @transaction.atomic
    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        customer_group = Group.objects.get(name='Customer')
        user.groups.add(customer_group)
        return user

    def validate_password(self, value):
        try:
            validate_password(value)
            return value
        except DjangoValidationError as exc:
            raise ValidationError(exc.messages)

    class Meta:
        model = User
        extra_kwargs = {
            "password": {"write_only": True},
        }
        fields = 'username', 'password'
