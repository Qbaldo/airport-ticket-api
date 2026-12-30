from django.contrib.auth.models import Group, User
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model


class RegistrationAPITestCase(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = get_user_model().objects.create_user(
            username="testuser",
            password="testpassword",

        )
        cls.user2 = get_user_model().objects.create_user(
            username="testuser2",
            password="testpassword"
        )
        cls.group = Group.objects.create(name="Customer")

    def test_registration(self):
        data = {
            "username": "testuser3",
            "password": "PORTLANDssss112a!",
        }
        response = self.client.post("/api/register/", data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(User.objects.count(), 3)
        self.assertEqual(
            response.data["message"],
            "Registration complete"
        )
        self.assertNotIn("password", response.data)
        record = get_user_model().objects.get(username=data["username"])
        self.assertEqual(record.username, "testuser3")
        self.assertTrue(record.groups.filter(name="Customer").exists())
        self.assertNotEqual(record.password, data["password"])
        self.assertTrue(record.check_password(data["password"]))

    def test_registration_duplicate_username(self):
        data = {
            "username": "testuser",
            "password": "PORTLANDssss112a!",

        }
        response = self.client.post("/api/register/", data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(User.objects.count(), 2)
        self.assertEqual(response.data["username"][0].code, "unique")
        self.assertEqual(
            str(response.data["username"][0]),
            "A user with that username already exists."
        )

    def test_registration_invalid_password(self):
        data = {
            "username": "testuser3",
            "password": "test",

        }
        response = self.client.post("/api/register/", data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(User.objects.count(), 2)
        self.assertEqual(response.data["password"][0].code, "invalid")
        self.assertEqual(
            str(response.data["password"][0]),
            "This password is too short. "
            "It must contain at least 8 characters."
        )

    def test_registration_no_password(self):
        data = {
            "username": "testuser3",
        }
        response = self.client.post("/api/register/", data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(User.objects.count(), 2)
        self.assertEqual(response.data["password"][0].code, "required")
        self.assertEqual(
            str(response.data["password"][0]),
            "This field is required."
        )

    def test_registration_no_username(self):
        data = {
            "password": "PORTLANDssss112a!",
        }
        response = self.client.post("/api/register/", data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(User.objects.count(), 2)
        self.assertEqual(response.data["username"][0].code, "required")
        self.assertEqual(
            str(response.data["username"][0]),
            "This field is required."
        )
