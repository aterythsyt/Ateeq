from django.test import TestCase
from django.urls import reverse


class BasicPageTests(TestCase):
    fixtures = []

    def test_home_page_loads(self):
        response = self.client.get(reverse('website:home'))
        self.assertEqual(response.status_code, 200)

    def test_contact_page_loads(self):
        response = self.client.get(reverse('website:contact'))
        self.assertEqual(response.status_code, 200)
