from rest_framework import serializers

from .models import Donation, Role, User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email", "phone", "role", "password"]
        extra_kwargs = {"password": {"write_only": True, "min_length": 6}}

    def validate_role(self, value):
        if value == Role.ADMIN:
            raise serializers.ValidationError("Cannot self-register as admin.")
        return value

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class DonationSerializer(serializers.ModelSerializer):
    donor_name = serializers.CharField(source="donor.username", read_only=True)
    volunteer_name = serializers.CharField(source="volunteer.username", read_only=True, default=None)

    class Meta:
        model = Donation
        fields = "__all__"
        read_only_fields = ["donor", "volunteer", "status", "delivered_to"]
