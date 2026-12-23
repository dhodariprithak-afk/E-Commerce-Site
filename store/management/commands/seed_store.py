"""Fill the store with sample categories and products.

Usage:
    python manage.py seed_store           # add anything missing
    python manage.py seed_store --reset   # delete all products/categories first

Images come from greatcart/static/images/items and are copied into MEDIA_ROOT.
"""
from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.core.management.base import BaseCommand
from django.db import transaction

from category.models import Category
from store.models import Product

ITEMS_DIR = Path(settings.BASE_DIR) / 'greatcart' / 'static' / 'images' / 'items'

CATEGORIES = [
    ('Shirts', 'shirts', 'Polos, tees and everyday tops.'),
    ('Jackets', 'jackets', 'Warm layers for cold days.'),
    ('Jeans', 'jeans', 'Denim shorts and jeans.'),
    ('Shoes', 'shoes', 'Sneakers and casual footwear.'),
    ('Accessories', 'accessories', 'Bags, sleeves and carry goods.'),
    ('Electronics', 'electronics', 'Gadgets, audio and smart home.'),
    ('Furniture', 'furniture', 'Comfortable pieces for your home.'),
]

# (name, slug, category slug, image file, price, stock, description)
PRODUCTS = [
    ('Classic Teal Polo Shirt', 'classic-teal-polo-shirt', 'shirts', '1.jpg', 25, 40,
     'Soft cotton piqué polo with a relaxed fit. Breathable for warm days and easy to dress up or down.'),
    ('Tan Parka with Faux Fur Hood', 'tan-parka-faux-fur-hood', 'jackets', '2.jpg', 120, 15,
     'Water-resistant parka with a quilted lining, a removable faux fur hood trim and four front pockets.'),
    ('Denim Shorts', 'denim-shorts', 'jeans', '3.jpg', 35, 30,
     'Mid-wash five-pocket denim shorts with a comfortable straight cut.'),
    ('Canvas Daypack', 'canvas-daypack', 'accessories', '4.jpg', 70, 25,
     'Light, durable backpack with a padded laptop sleeve, top handles and adjustable straps.'),
    ('Leather Laptop Sleeve', 'leather-laptop-sleeve', 'accessories', '5.jpg', 59, 20,
     'Slim full-grain leather sleeve with a microfiber lining that protects a 13" laptop from scratches.'),
    ('Upholstered Armchair', 'upholstered-armchair', 'furniture', '6.jpg', 249, 6,
     'Deep-seated armchair in charcoal fabric with high-resilience foam cushions.'),
    ('Smart Watch Series 4', 'smart-watch-series-4', 'electronics', '7.jpg', 399, 12,
     'Fitness tracking, heart-rate monitoring and notifications on your wrist. Water resistant to 50 m.'),
    ('Wireless Earbuds', 'wireless-earbuds', 'electronics', '8.jpg', 159, 35,
     'True wireless earbuds with a charging case, quick pairing and up to 24 hours of total battery life.'),
    ('Noise-Cancelling Headphones', 'noise-cancelling-headphones', 'electronics', '9.jpg', 279, 10,
     'Over-ear headphones with active noise cancellation, soft memory-foam cushions and 20-hour battery.'),
    ('Smart Thermostat', 'smart-thermostat', 'electronics', '10.jpg', 169, 0,
     'Learns your schedule and adjusts the temperature automatically. Control it from your phone.'),
    ('4K Action Camera', '4k-action-camera', 'electronics', '11.jpg', 349, 8,
     'Rugged, waterproof camera that records 4K60 video with built-in stabilisation.'),
    ('Navy Leather High-Top Sneakers', 'navy-leather-high-top-sneakers', 'shoes', '12.jpg', 89, 18,
     'Hand-finished leather high-tops with a cushioned insole and a classic rubber cupsole.'),
]


class Command(BaseCommand):
    help = 'Create sample categories and products for the store.'

    def add_arguments(self, parser):
        parser.add_argument('--reset', action='store_true',
                            help='Delete existing products and categories first.')

    @transaction.atomic
    def handle(self, *args, **options):
        if options['reset']:
            Product.objects.all().delete()
            Category.objects.all().delete()
            self.stdout.write('Deleted existing products and categories.')

        categories = {}
        for name, slug, description in CATEGORIES:
            cat, created = Category.objects.get_or_create(
                slug=slug, defaults={'category_name': name, 'description': description})
            categories[slug] = cat
            if created:
                self.stdout.write(f'  + category {name}')

        added = 0
        for name, slug, cat_slug, image, price, stock, description in PRODUCTS:
            if Product.objects.filter(slug=slug).exists():
                continue
            product = Product(
                product_name=name, slug=slug, category=categories[cat_slug],
                price=price, stock=stock, description=description, is_available=True,
            )
            with open(ITEMS_DIR / image, 'rb') as fh:
                product.image.save(f'{slug}{Path(image).suffix}', File(fh), save=False)
            product.save()
            added += 1
            self.stdout.write(f'  + product {name}')

        # Give each category a picture (its first product's image) if it has none.
        for cat in categories.values():
            first = cat.product_set.order_by('id').first()
            if first and not cat.cat_image:
                cat.cat_image = first.image.name
                cat.save(update_fields=['cat_image'])

        self.stdout.write(self.style.SUCCESS(
            f'Done: {Category.objects.count()} categories, {Product.objects.count()} products '
            f'({added} new).'))
