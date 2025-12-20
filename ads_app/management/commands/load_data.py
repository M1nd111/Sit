import csv
from pathlib import Path
from django.core.management.base import BaseCommand
from ads_app.models import Category, Country, Product


class Command(BaseCommand):
    help = "Загрузка данных из Winter_Food_and_Beverages.csv"

    def handle(self, *args, **options):
        csv_path = Path(__file__).resolve().parent.parent.parent.parent / "Winter_Food_and_Beverages.csv"

        if not csv_path.exists():
            self.stdout.write(self.style.ERROR("Файл Winter_Food_and_Beverages.csv не найден в корне проекта!"))
            return

        categories = {}
        countries = {}
        products = []

        with open(csv_path, encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                cat_name = row["Item"].strip()
                country_name = row["Origin"].strip()

                category = categories.setdefault(cat_name, Category.objects.get_or_create(name=cat_name)[0])
                country = countries.setdefault(country_name, Country.objects.get_or_create(name=country_name)[0])

                calories = row["Calories"].strip()
                calories = int(float(calories)) if calories else None

                rating = row["Rating"].strip()
                rating = float(rating) if rating else None

                popularity = float(row["Popularity_Score"])

                products.append(Product(
                    category=category,
                    country=country,
                    type=row["Type"],
                    season=row["Season"],
                    price=row["Price(USD)"],
                    calories=calories,
                    rating=rating,
                    popularity=popularity,
                ))

        Product.objects.bulk_create(products, ignore_conflicts=True)
        self.stdout.write(
            self.style.SUCCESS(f"Успешно загружено {len(products)} записей из Winter_Food_and_Beverages.csv"))