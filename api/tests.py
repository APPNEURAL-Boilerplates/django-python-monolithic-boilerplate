from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Item


class RootTests(APITestCase):
    def test_root_returns_service_info(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(response.data['ok'])
        self.assertIn('service', response.data)


class HealthTests(APITestCase):
    def test_health_returns_healthy(self):
        response = self.client.get('/health/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(response.data['ok'])
        self.assertEqual(response.data['status'], 'healthy')


class ItemTests(APITestCase):
    def test_create_item(self):
        payload = {"name": "Test Item", "description": "A test item", "price": "9.99"}
        response = self.client.post('/api/v1/items/', payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(response.data['ok'])
        self.assertEqual(response.data['data']['item']['name'], 'Test Item')

    def test_list_items(self):
        Item.objects.create(name="Item 1", price=10.00)
        Item.objects.create(name="Item 2", price=20.00)
        response = self.client.get('/api/v1/items/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['data']['items']), 2)

    def test_get_item(self):
        item = Item.objects.create(name="Item", price=10.00)
        response = self.client.get(f'/api/v1/items/{item.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['data']['item']['name'], 'Item')

    def test_get_item_not_found(self):
        response = self.client.get('/api/v1/items/123e4567-e89b-12d3-a456-426614174000/')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertFalse(response.data['ok'])

    def test_update_item(self):
        item = Item.objects.create(name="Old Name", price=10.00)
        response = self.client.patch(f'/api/v1/items/{item.id}/', {"name": "New Name"}, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['data']['item']['name'], 'New Name')

    def test_delete_item(self):
        item = Item.objects.create(name="To Delete", price=10.00)
        response = self.client.delete(f'/api/v1/items/{item.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Item.objects.filter(id=item.id).exists())

    def test_invalid_json_returns_400(self):
        response = self.client.post('/api/v1/items/', {"name": ""}, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertFalse(response.data['ok'])
