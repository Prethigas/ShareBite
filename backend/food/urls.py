from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import DonationViewSet, LoginView, RegisterView, stats

router = DefaultRouter()
router.register("donations", DonationViewSet, basename="donation")

urlpatterns = [
    path("register/", RegisterView.as_view()),
    path("login/", LoginView.as_view()),
    path("stats/", stats),
    path("", include(router.urls)),
]
