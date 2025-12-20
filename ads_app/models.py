from django.db import models

class Category(models.Model):  # Было AgeGroup
    name = models.CharField("Название продукта", max_length=50, unique=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Категория продукта"
        verbose_name_plural = "Категории продуктов"


class Country(models.Model):  # Было SalaryRange
    name = models.CharField("Страна происхождения", max_length=50, unique=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Страна"
        verbose_name_plural = "Страны"


class Product(models.Model):  # Было User + Advertisement
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Продукт")
    country = models.ForeignKey(Country, on_delete=models.CASCADE, verbose_name="Страна")
    type = models.CharField("Тип (Drink/Snack/Soup)", max_length=20)
    season = models.CharField(max_length=20)
    price = models.DecimalField("Цена (USD)", max_digits=8, decimal_places=2)
    calories = models.PositiveIntegerField("Калории", null=True, blank=True)
    rating = models.DecimalField("Рейтинг", max_digits=3, decimal_places=1, null=True, blank=True)
    popularity = models.DecimalField("Популярность", max_digits=4, decimal_places=1)

    def __str__(self):
        return f"{self.category} — {self.country}"

    class Meta:
        verbose_name = "Продукт"
        verbose_name_plural = "Продукты"