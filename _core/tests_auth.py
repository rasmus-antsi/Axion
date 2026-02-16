from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class AuthFlowTests(TestCase):
    def test_signup_creates_user_and_logs_in(self):
        response = self.client.post(
            reverse("signup"),
            {
                "username": "newuser",
                "password1": "AxionTestPass123!",
                "password2": "AxionTestPass123!",
            },
            follow=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(get_user_model().objects.filter(username="newuser").exists())
        self.assertTrue(response.context["user"].is_authenticated)

    def test_login_and_logout(self):
        user = get_user_model().objects.create_user(username="tester", password="AxionTestPass123!")

        login_response = self.client.post(
            reverse("login"),
            {"username": user.username, "password": "AxionTestPass123!"},
            follow=True,
        )
        self.assertEqual(login_response.status_code, 200)
        self.assertTrue(login_response.context["user"].is_authenticated)

        logout_response = self.client.post(reverse("logout"), follow=True)
        self.assertEqual(logout_response.status_code, 200)
        self.assertFalse(logout_response.context["user"].is_authenticated)
