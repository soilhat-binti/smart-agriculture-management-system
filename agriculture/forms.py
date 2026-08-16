from django import forms

from .models import (
    Farmer,
    Farm,
    Crop,
    Livestock,
    AgricultureInput,
    Harvest,
)


class FarmerForm(forms.ModelForm):

    class Meta:
        model = Farmer

        fields = [
            'full_name',
            'email',
            'phone',
            'gender',
            'address',
            'photo',
        ]

        widgets = {
            'full_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter farmer full name',
                }
            ),

            'email': forms.EmailInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter email address',
                }
            ),

            'phone': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter phone number',
                }
            ),

            'gender': forms.Select(
                choices=[
                    ('Male', 'Male'),
                    ('Female', 'Female'),
                ],
                attrs={
                    'class': 'form-control',
                }
            ),

            'address': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter address',
                    'rows': 3,
                }
            ),

            'photo': forms.ClearableFileInput(
                attrs={
                    'class': 'form-control',
                }
            ),
        }


class FarmForm(forms.ModelForm):

    class Meta:
        model = Farm

        fields = [
            'farmer',
            'farm_name',
            'location',
            'size',
            'soil_type',
        ]

        widgets = {
            'farmer': forms.Select(
                attrs={
                    'class': 'form-control',
                }
            ),

            'farm_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter farm name',
                }
            ),

            'location': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter farm location',
                }
            ),

            'size': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter farm size',
                    'step': '0.01',
                }
            ),

            'soil_type': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter soil type',
                }
            ),
        }


class CropForm(forms.ModelForm):

    class Meta:
        model = Crop

        fields = [
            'farm',
            'crop_name',
            'variety',
            'planting_date',
            'expected_harvest_date',
            'status',
        ]

        widgets = {
            'farm': forms.Select(
                attrs={
                    'class': 'form-control',
                }
            ),

            'crop_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter crop name',
                }
            ),

            'variety': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter crop variety',
                }
            ),

            'planting_date': forms.DateInput(
                attrs={
                    'class': 'form-control',
                    'type': 'date',
                }
            ),

            'expected_harvest_date': forms.DateInput(
                attrs={
                    'class': 'form-control',
                    'type': 'date',
                }
            ),

            'status': forms.Select(
                choices=[
                    ('Growing', 'Growing'),
                    ('Ready', 'Ready for Harvest'),
                    ('Harvested', 'Harvested'),
                ],
                attrs={
                    'class': 'form-control',
                }
            ),
        }


class LivestockForm(forms.ModelForm):

    class Meta:
        model = Livestock

        fields = [
            'farm',
            'animal_type',
            'breed',
            'quantity',
            'date_added',
        ]

        widgets = {
            'farm': forms.Select(
                attrs={
                    'class': 'form-control',
                }
            ),

            'animal_type': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'e.g. Cattle',
                }
            ),

            'breed': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter breed',
                }
            ),

            'quantity': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'min': '1',
                }
            ),

            'date_added': forms.DateInput(
                attrs={
                    'class': 'form-control',
                    'type': 'date',
                }
            ),
        }


class AgricultureInputForm(forms.ModelForm):

    class Meta:
        model = AgricultureInput

        fields = [
            'farm',
            'input_name',
            'input_type',
            'quantity',
            'unit',
            'cost',
            'date_used',
        ]

        widgets = {
            'farm': forms.Select(
                attrs={
                    'class': 'form-control',
                }
            ),

            'input_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'e.g. Fertilizer',
                }
            ),

            'input_type': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'e.g. Organic',
                }
            ),

            'quantity': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'step': '0.01',
                }
            ),

            'unit': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'e.g. kg',
                }
            ),

            'cost': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'step': '0.01',
                }
            ),

            'date_used': forms.DateInput(
                attrs={
                    'class': 'form-control',
                    'type': 'date',
                }
            ),
        }


class HarvestForm(forms.ModelForm):

    class Meta:
        model = Harvest

        fields = [
            'farm',
            'crop',
            'harvest_date',
            'quantity',
            'unit',
            'quality',
            'selling_price',
        ]

        widgets = {
            'farm': forms.Select(
                attrs={
                    'class': 'form-control',
                }
            ),

            'crop': forms.Select(
                attrs={
                    'class': 'form-control',
                }
            ),

            'harvest_date': forms.DateInput(
                attrs={
                    'class': 'form-control',
                    'type': 'date',
                }
            ),

            'quantity': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'step': '0.01',
                }
            ),

            'unit': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'e.g. kg',
                }
            ),

            'quality': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'e.g. Good',
                }
            ),

            'selling_price': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'step': '0.01',
                }
            ),
        }