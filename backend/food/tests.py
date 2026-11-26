from django.utils import timezone
from rest_framework.test import APITestCase

from .models import User


class DonationFlowTest(APITestCase):
    def _login(self, username, role):
        self.client.post("/api/register/", {"username": username, "password": "pass1234", "role": role})
        res = self.client.post("/api/login/", {"username": username, "password": "pass1234"})
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {res.data['token']}")

    def test_full_lifecycle(self):
        self._login("ravi", "donor")
        res = self.client.post("/api/donations/", {
            "food_name": "Biryani", "quantity": "20 meals", "address": "T Nagar",
            "pickup_before": timezone.now().isoformat(),
        })
        self.assertEqual(res.status_code, 201)
        did = res.data["id"]

        self._login("anu", "volunteer")
        self.assertEqual(self.client.post(f"/api/donations/{did}/accept/").data["status"], "accepted")
        res = self.client.post(f"/api/donations/{did}/deliver/", {"delivered_to": "Hope Orphanage"})
        self.assertEqual(res.data["status"], "delivered")

        User.objects.create_superuser("boss", password="pass1234")
        res = self.client.post("/api/login/", {"username": "boss", "password": "pass1234"})
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {res.data['token']}")
        self.assertEqual(self.client.get("/api/stats/").data["delivered"], 1)

    def test_cannot_register_admin(self):
        res = self.client.post("/api/register/", {"username": "x", "password": "pass1234", "role": "admin"})
        self.assertEqual(res.status_code, 400)
