from airport.tests.base import BaseViewsTest
from airport.models import Ticket
from rest_framework import status


class TicketViewTest(BaseViewsTest):
    def test_get_ticket_list(self):
        response = self.client.get("/api/ticket/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertCountEqual(
            [ticket["row"] for ticket in response.data["results"]],
            [8, 10])
        self.assertTrue(0 <= len(response.data["results"]) <= 20)
        self.assertEqual(response.data["count"], 2)

    def test_get_ticket_detail(self):
        response = self.client.get(f"/api/ticket/{self.ticket1.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["row"], 10)

    def test_get_wrong_ticket_detail(self):
        response = self.client.get("/api/ticket/77/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(Ticket.objects.count(), 2)

    def test_get_filtered_ticket_list(self):
        response = self.client.get(f"/api/ticket/?order={self.order1.id}")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        tickets = [data["row"] for data in response.data["results"]]
        self.assertCountEqual(tickets, [10])
        self.assertEqual(Ticket.objects.count(), 2)
        self.assertEqual(response.data["count"], 1)

    def test_post_ticket(self):
        data = {
            "row": 10,
            "seat": 8,
            "flight": self.flight1.id,
            "order": self.order1.id,
        }
        response = self.client.post("/api/ticket/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        self.assertEqual(Ticket.objects.count(), 3)
        self.assertEqual(response.data["row"], data["row"])
        self.assertEqual(response.data["seat"], data["seat"])
        self.assertEqual(response.data["flight"], data["flight"])
        self.assertEqual(response.data["order"], data["order"])

    def test_post_wrong_ticket(self):
        data = {
            "row": 10,
            "seat": 8,
            "flight": 5,
            "order": 7,
        }
        response = self.client.post("/api/ticket/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Ticket.objects.count(), 2)

    def test_post_unavailable_ticket(self):
        # Seat 10/4 is already occupied on this flight.
        data = {
            "row": 10,
            "seat": 4,
            "flight": self.flight1.id,
            "order": self.order1.id,
        }
        response = self.client.post("/api/ticket/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Ticket.objects.count(), 2)

    def test_put_ticket(self):
        data = {
            "row": 1,
            "seat": 2,
            "flight": self.flight1.id,
            "order": self.order1.id,
        }
        response = self.client.put(
            f"/api/ticket/{self.ticket1.id}/",
            data, format="json")
        self.assertEqual(
            response.status_code,
            status.HTTP_405_METHOD_NOT_ALLOWED)
        self.assertEqual(Ticket.objects.count(), 2)

    def test_patch_ticket(self):
        data = {
            "row": 1,
        }
        response = self.client.patch(
            f"/api/ticket/{self.ticket1.id}/",
            data, format="json")
        self.assertEqual(
            response.status_code,
            status.HTTP_405_METHOD_NOT_ALLOWED)
        self.assertEqual(Ticket.objects.count(), 2)

    def test_delete_ticket(self):
        response = self.client.delete(f"/api/ticket/{self.ticket1.id}/")
        self.assertEqual(
            response.status_code,
            status.HTTP_405_METHOD_NOT_ALLOWED)
        self.assertEqual(Ticket.objects.count(), 2)
