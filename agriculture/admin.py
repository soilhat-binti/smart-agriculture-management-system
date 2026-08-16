from django.contrib import admin

from .models import (
    Farmer,
    Farm,
    Crop,
    Livestock,
    AgricultureInput,
    Harvest,
)


@admin.register(Farmer)
class FarmerAdmin(admin.ModelAdmin):

    list_display = (
        'full_name',
        'email',
        'phone',
        'gender',
        'address',
    )

    search_fields = (
        'full_name',
        'email',
        'phone',
    )


@admin.register(Farm)
class FarmAdmin(admin.ModelAdmin):

    list_display = (
        'farm_name',
        'farmer',
        'location',
        'size',
        'soil_type',
    )

    search_fields = (
        'farm_name',
        'location',
        'soil_type',
        'farmer__full_name',
    )


@admin.register(Crop)
class CropAdmin(admin.ModelAdmin):

    list_display = (
        'crop_name',
        'farm',
        'variety',
        'planting_date',
        'expected_harvest_date',
        'status',
    )

    search_fields = (
        'crop_name',
        'variety',
        'status',
    )


@admin.register(Livestock)
class LivestockAdmin(admin.ModelAdmin):

    list_display = (
        'animal_type',
        'breed',
        'farm',
        'quantity',
        'date_added',
    )

    search_fields = (
        'animal_type',
        'breed',
        'farm__farm_name',
    )


@admin.register(AgricultureInput)
class AgricultureInputAdmin(admin.ModelAdmin):

    list_display = (
        'input_name',
        'input_type',
        'farm',
        'quantity',
        'unit',
        'cost',
        'date_used',
    )

    search_fields = (
        'input_name',
        'input_type',
        'farm__farm_name',
    )


@admin.register(Harvest)
class HarvestAdmin(admin.ModelAdmin):

    list_display = (
        'crop',
        'farm',
        'harvest_date',
        'quantity',
        'unit',
        'quality',
        'selling_price',
    )

    search_fields = (
        'crop__crop_name',
        'farm__farm_name',
        'quality',
    )