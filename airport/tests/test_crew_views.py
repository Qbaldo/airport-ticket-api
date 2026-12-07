from airport.tests.base import BaseViewsTest
from airport.models import Crew
from rest_framework import status


class CrewViewTest(BaseViewsTest):
    def test_get_crew_list(self):
        i = 3
        while i < 24:
            Crew.objects.create(
                first_name="aaa",
                last_name="bbb",
            )
            i += 1
        response = self.client.get("/api/crew/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data["results"]), 20)
        self.assertTrue(0 <= len(response.data["results"]) <= 20)
        self.assertEqual(response.data["count"], 23)
        response = self.client.get("/api/crew/?page=2")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data["results"]), 3)
        self.assertEqual(response.data["count"], 23)
        self.assertIsNone(response.data["next"])
        self.assertIsNotNone(response.data["previous"])

    def test_get_crew_detail(self):
        response = self.client.get(f"/api/crew/{self.crew1.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["first_name"], "Jan")
        self.assertEqual(response.data["last_name"], "Kowalski")

    def test_get_crew_wrong_detail(self):
        response = self.client.get("/api/crew/77/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_post_crew(self):
        data = {
            "first_name": "Olgierd",
            "last_name": "Jarocky",
        }
        response = self.client.post("/api/crew/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["first_name"], "Olgierd")
        self.assertEqual(response.data["last_name"], "Jarocky")
        self.assertEqual(Crew.objects.count(), 3)

    def test_post_wrong_crew(self):
        data = {
            "first_name": "Olgierd",
        }
        response = self.client.post("/api/crew/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            response.data["last_name"][0],
            "This field is required.")
        self.assertEqual(Crew.objects.count(), 2)

    def test_put_crew(self):
        data = {
            "first_name": "Olgierd",
            "last_name": "Jarocky",
        }
        response = self.client.put(
            f"/api/crew/{self.crew1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["first_name"], "Olgierd")
        crew = Crew.objects.get(pk=self.crew1.pk)
        self.assertEqual(crew.first_name, "Olgierd")
        self.assertEqual(crew.last_name, "Jarocky")

    def test_put_wrong_crew(self):
        data = {
            "first_name": "Olgierd",
        }
        response = self.client.put(
            f"/api/crew/{self.crew1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        crew = Crew.objects.get(pk=self.crew1.pk)
        self.assertEqual(crew.first_name, self.crew1.first_name)
        self.assertEqual(crew.last_name, self.crew1.last_name)

    def test_patch_crew(self):
        data = {
            "first_name": "Olgierd",
        }
        response = self.client.patch(
            f"/api/crew/{self.crew1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["first_name"], "Olgierd")
        crew = Crew.objects.get(pk=self.crew1.pk)
        self.assertEqual(crew.first_name, "Olgierd")
        self.assertEqual(crew.last_name, "Kowalski")

    def test_patch_wrong_crew(self):
        data = {
            "first_name": "A" * 101,
            "last_name": "Jarocky",
        }
        response = self.client.patch(
            f"/api/crew/{self.crew1.id}/",
            data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        crew = Crew.objects.get(pk=self.crew1.pk)
        self.assertEqual(crew.first_name, self.crew1.first_name)
        self.assertEqual(crew.last_name, self.crew1.last_name)

    def test_delete_crew(self):
        response = self.client.delete(f"/api/crew/{self.crew1.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(
            Crew.objects.filter(pk=self.crew1.pk).exists()
        )
        self.assertEqual(Crew.objects.count(), 1)

    def test_delete_wrong_crew(self):
        response = self.client.delete("/api/crew/77/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(Crew.objects.count(), 2)
