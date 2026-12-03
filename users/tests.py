from django.test import TestCase

# Create your tests here.


class UserTestCase(TestCase):
    """ Test Case example """

    def setUp(self) -> None:
        self.name = "user_test_case"

    def test_user(self):
        """ test example """
        self.assertEqual(1, 1)


class SchemaEndpointTest(TestCase):
    def test_schema_returns_200(self):
        response = self.client.get("/schema/")
        self.assertEqual(response.status_code, 200)


class SwaggerEndpointTest(TestCase):
    def test_swagger_returns_200(self):
        response = self.client.get("/swagger/")

        self.assertEqual(response.status_code, 200)


class TokenAuthEndpointTest(TestCase):
    def test_invalid_credentials_do_not_return_token(self):
        response = self.client.post(
            "/api/token-auth/",
            {"username": "usuario_inexistente", "password": "senha_invalida"},
        )

        self.assertEqual(response.status_code, 400)
        self.assertNotIn("token", response.json())
