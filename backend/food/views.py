from django.db.models import Q
from rest_framework import generics, mixins, viewsets
from rest_framework.authtoken.models import Token
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from .models import Donation, Role, Status, User
from .permissions import IsAdminRole
from .serializers import DonationSerializer, UserSerializer


from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to My Django Project!")

class RegisterView(generics.CreateAPIView):
    serializer_class = UserSerializer
    permission_classes = [AllowAny]
    authentication_classes = []


class LoginView(ObtainAuthToken):
    authentication_classes = []

    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data["user"]
        token, _ = Token.objects.get_or_create(user=user)
        return Response({"token": token.key, "user": UserSerializer(user).data})


class DonationViewSet(
    mixins.CreateModelMixin,
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    mixins.DestroyModelMixin,
    viewsets.GenericViewSet,
):
    serializer_class = DonationSerializer

    def get_queryset(self):
        user = self.request.user
        qs = Donation.objects.select_related("donor", "volunteer")
        if user.role == Role.DONOR:
            return qs.filter(donor=user)
        if user.role == Role.VOLUNTEER:
            return qs.filter(Q(status=Status.AVAILABLE) | Q(volunteer=user))
        return qs  # admin sees everything

    def perform_create(self, serializer):
        if self.request.user.role != Role.DONOR:
            raise PermissionDenied("Only donors can post food.")
        serializer.save(donor=self.request.user)

    def perform_destroy(self, instance):
        if self.request.user.role == Role.VOLUNTEER:
            raise PermissionDenied("Volunteers cannot delete donations.")
        instance.delete()

    @action(detail=True, methods=["post"])
    def accept(self, request, pk=None):
        donation = self.get_object()
        if request.user.role != Role.VOLUNTEER:
            raise PermissionDenied("Only volunteers can accept pickups.")
        if donation.status != Status.AVAILABLE:
            return Response({"detail": "Already taken by another volunteer."}, status=400)
        donation.volunteer, donation.status = request.user, Status.ACCEPTED
        donation.save()
        return Response(self.get_serializer(donation).data)

    @action(detail=True, methods=["post"])
    def deliver(self, request, pk=None):
        donation = self.get_object()
        if donation.volunteer != request.user or donation.status != Status.ACCEPTED:
            raise PermissionDenied("Not your pickup.")
        donation.delivered_to = request.data.get("delivered_to", "").strip() or "Needy people"
        donation.status = Status.DELIVERED
        donation.save()
        return Response(self.get_serializer(donation).data)


@api_view(["GET"])
@permission_classes([IsAdminRole])
def stats(request):
    count = lambda **kw: Donation.objects.filter(**kw).count()  # noqa: E731
    return Response(
        {
            "total": Donation.objects.count(),
            "available": count(status=Status.AVAILABLE),
            "accepted": count(status=Status.ACCEPTED),
            "delivered": count(status=Status.DELIVERED),
            "donors": User.objects.filter(role=Role.DONOR).count(),
            "volunteers": User.objects.filter(role=Role.VOLUNTEER).count(),
        }
    )
