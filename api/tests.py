from django.test import TestCase
from .models import Item


class ItemTestCase(TestCase):
    def setUp(self):
        Item.objects.create(name='Test Item', description='Sample')

    def test_item_created(self):
        item = Item.objects.get(name='Test Item')
        self.assertEqual(item.description, 'Sample')
