from django.core.management.base import BaseCommand
from faker import Faker
from django.utils import timezone
from datetime import timedelta
import random

from store.models import Product, Customer, Stock, Sales

fake = Faker("en_IN")

PRODUCTS = [
    "Classic Cotton T-Shirt","Premium Polo T-Shirt","Oversized Hoodie","Slim Fit Jeans",
    "Denim Jacket","Leather Jacket","Formal Shirt","Casual Shirt","Printed Kurti",
    "Designer Saree","Ethnic Kurta","Track Pants","Cargo Pants","Sports Shorts",
    "Running Shoes","Sneakers","Leather Shoes","Sandals","Slippers","High Heels",
    "Handbag","Backpack","Wallet","Leather Belt","Cap","Beanie","Sunglasses","Watch",
    "Silver Ring","Gold Necklace","Bracelet","Scarf","Winter Sweater","Blazer","Suit",
    "Party Dress","Maxi Dress","Crop Top","Tank Top","Palazzo","Leggings","Joggers",
    "Kids T-Shirt","Kids Jeans","Baby Romper","School Shoes","Sports Jersey","Raincoat",
    "Windcheater","Duffel Bag","Laptop Bag","Travel Bag","Perfume","Face Wash",
    "Lipstick","Foundation","Moisturizer","Shampoo","Hair Oil","Smart Watch",
    "Bluetooth Earbuds","Phone Cover","Power Bank","Yoga Mat","Football","Cricket Bat",
    "Cricket Ball","Water Bottle","Lunch Box","Formal Trouser","Tie","Bow Tie",
    "Cufflinks","Socks","Thermal Wear","Puffer Jacket","Canvas Shoes","Loafers",
    "Flip Flops","Silk Saree","Wedding Lehenga","Sherwani","Night Suit","Sleepwear",
    "Kids Hoodie","Baby Shoes","Pendant","Earrings","Makeup Kit","Hair Dryer",
    "Face Serum","Hand Cream","Body Lotion","Sports Cap","Travel Pillow","Gym Bag",
    "Fashion Belt","Printed Hoodie","Denim Shorts"
]
CATEGORIES=["Men","Women","Kids","Footwear","Accessories"]
CITIES=["Delhi","Mumbai","Indore","Bhopal","Gwalior","Raipur","Lucknow","Jaipur","Pune","Nagpur","Hyderabad","Bengaluru","Chennai","Kolkata","Surat","Ahmedabad","Noida","Gurugram","Jabalpur","Ujjain"]

class Command(BaseCommand):
    help="Generate_data STYLEVA database"

    def handle(self,*args,**kwargs):
        Sales.objects.all().delete()
        Stock.objects.all().delete()
        Customer.objects.all().delete()
        Product.objects.all().delete()

        products=[]
        for p in PRODUCTS:
            products.append(Product.objects.create(
                name=p,
                category=random.choice(CATEGORIES),
                price=random.randint(299,4999)
            ))
        while len(products)<100:
            products.append(Product.objects.create(
                name=f"Fashion Product {len(products)+1}",
                category=random.choice(CATEGORIES),
                price=random.randint(299,4999)
            ))

        customers=[]
        for _ in range(1000):
            customers.append(Customer.objects.create(
                name=fake.name(),
                phone=str(random.randint(6000000000,9999999999)),
                city=random.choice(CITIES)
            ))

        for p in products:
            Stock.objects.create(product=p,quantity=random.randint(20,300))

        for _ in range(1500):
            s=Sales.objects.create(
                product=random.choice(products),
                customer=random.choice(customers),
                quantity=random.randint(1,5)
            )
            try:
                s.sale_date=timezone.now().date()-timedelta(days=random.randint(0,365))
                s.save(update_fields=["sale_date"])
            except Exception:
                pass

        self.stdout.write(self.style.SUCCESS("STYLEVA demo data created."))
