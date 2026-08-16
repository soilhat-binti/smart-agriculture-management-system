from django.db import models
from django.contrib.auth.models import User


class Farmer(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    full_name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)
    gender = models.CharField(max_length=20)
    address = models.TextField()
    photo = models.ImageField(
        upload_to='farmers/',
        null=True,
        blank=True
    )

    def __str__(self):
        return self.full_name


class Farm(models.Model):
    farmer = models.ForeignKey(
        Farmer,
        on_delete=models.CASCADE,
        related_name='farms'
    )

    farm_name = models.CharField(max_length=150)
    location = models.CharField(max_length=200)
    size = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )
    soil_type = models.CharField(max_length=100)

    def __str__(self):
        return self.farm_name


class Crop(models.Model):
    farm = models.ForeignKey(
        Farm,
        on_delete=models.CASCADE,
        related_name='crops'
    )

    crop_name = models.CharField(max_length=100)
    variety = models.CharField(max_length=100)
    planting_date = models.DateField()
    expected_harvest_date = models.DateField()
    status = models.CharField(
        max_length=50,
        default='Growing'
    )

    def __str__(self):
        return self.crop_name


class Livestock(models.Model):
    farm = models.ForeignKey(
        Farm,
        on_delete=models.CASCADE,
        related_name='livestock'
    )

    animal_type = models.CharField(max_length=100)
    breed = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField()
    date_added = models.DateField()

    def __str__(self):
        return f"{self.animal_type} - {self.farm.farm_name}"


class AgricultureInput(models.Model):
    farm = models.ForeignKey(
        Farm,
        on_delete=models.CASCADE,
        related_name='inputs'
    )

    input_name = models.CharField(max_length=150)
    input_type = models.CharField(max_length=100)
    quantity = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )
    unit = models.CharField(max_length=50)
    cost = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )
    date_used = models.DateField()

    def __str__(self):
        return self.input_name


class Harvest(models.Model):
    farm = models.ForeignKey(
        Farm,
        on_delete=models.CASCADE,
        related_name='harvests'
    )

    crop = models.ForeignKey(
        Crop,
        on_delete=models.CASCADE,
        related_name='harvests'
    )

    harvest_date = models.DateField()

    quantity = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    unit = models.CharField(max_length=50)
    quality = models.CharField(max_length=100)

    selling_price = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    def __str__(self):
        return f"{self.crop.crop_name} Harvest"