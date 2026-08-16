from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import (
    FarmerForm,
    FarmForm,
    CropForm,
    LivestockForm,
    AgricultureInputForm,
    HarvestForm,
)

from .models import (
    Farmer,
    Farm,
    Crop,
    Livestock,
    AgricultureInput,
    Harvest,
)


# ============================================================
# LOGIN
# ============================================================

def login_view(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('dashboard')

        messages.error(
            request,
            'Invalid username or password.'
        )

    return render(
        request,
        'agriculture/login.html'
    )


def logout_view(request):

    logout(request)

    return redirect('login')


# ============================================================
# DASHBOARD
# ============================================================

@login_required
def dashboard(request):

    context = {
        'farmer_count': Farmer.objects.count(),
        'farm_count': Farm.objects.count(),
        'crop_count': Crop.objects.count(),
        'livestock_count': Livestock.objects.count(),
        'input_count': AgricultureInput.objects.count(),
        'harvest_count': Harvest.objects.count(),
    }

    return render(
        request,
        'agriculture/dashboard.html',
        context
    )


# ============================================================
# FARMERS
# ============================================================

@login_required
def farmer_list(request):

    search = request.GET.get('search', '')

    farmers = Farmer.objects.all().order_by('-id')

    if search:
        farmers = farmers.filter(
            full_name__icontains=search
        ) | farmers.filter(
            email__icontains=search
        ) | farmers.filter(
            phone__icontains=search
        ) | farmers.filter(
            address__icontains=search
        )

    return render(
        request,
        'agriculture/list.html',
        {
            'title': 'Farmers',
            'items': farmers,
            'search': search,
            'add_url': 'farmer_create',
            'edit_url': 'farmer_update',
            'delete_url': 'farmer_delete',
            'type': 'farmer',
        }
    )


@login_required
def farmer_create(request):

    if request.method == 'POST':

        form = FarmerForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Farmer added successfully.'
            )

            return redirect('farmer_list')

    else:
        form = FarmerForm()

    return render(
        request,
        'agriculture/form.html',
        {
            'form': form,
            'title': 'Add Farmer',
            'back_url': 'farmer_list',
        }
    )


@login_required
def farmer_update(request, pk):

    farmer = get_object_or_404(
        Farmer,
        pk=pk
    )

    if request.method == 'POST':

        form = FarmerForm(
            request.POST,
            request.FILES,
            instance=farmer
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Farmer updated successfully.'
            )

            return redirect('farmer_list')

    else:

        form = FarmerForm(
            instance=farmer
        )

    return render(
        request,
        'agriculture/form.html',
        {
            'form': form,
            'title': 'Edit Farmer',
            'back_url': 'farmer_list',
        }
    )


@login_required
def farmer_delete(request, pk):

    farmer = get_object_or_404(
        Farmer,
        pk=pk
    )

    if request.method == 'POST':

        farmer.delete()

        messages.success(
            request,
            'Farmer deleted successfully.'
        )

        return redirect('farmer_list')

    return render(
        request,
        'agriculture/confirm_delete.html',
        {
            'object': farmer,
            'title': 'Delete Farmer',
            'back_url': 'farmer_list',
        }
    )


# ============================================================
# FARMS
# ============================================================

@login_required
def farm_list(request):

    search = request.GET.get('search', '')

    farms = Farm.objects.select_related(
        'farmer'
    ).all().order_by('-id')

    if search:

        farms = farms.filter(
            farm_name__icontains=search
        ) | farms.filter(
            location__icontains=search
        ) | farms.filter(
            soil_type__icontains=search
        ) | farms.filter(
            farmer__full_name__icontains=search
        )

    return render(
        request,
        'agriculture/list.html',
        {
            'title': 'Farms',
            'items': farms,
            'search': search,
            'add_url': 'farm_create',
            'edit_url': 'farm_update',
            'delete_url': 'farm_delete',
            'type': 'farm',
        }
    )


@login_required
def farm_create(request):

    if request.method == 'POST':

        form = FarmForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Farm added successfully.'
            )

            return redirect('farm_list')

    else:
        form = FarmForm()

    return render(
        request,
        'agriculture/form.html',
        {
            'form': form,
            'title': 'Add Farm',
            'back_url': 'farm_list',
        }
    )


@login_required
def farm_update(request, pk):

    farm = get_object_or_404(
        Farm,
        pk=pk
    )

    if request.method == 'POST':

        form = FarmForm(
            request.POST,
            instance=farm
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Farm updated successfully.'
            )

            return redirect('farm_list')

    else:

        form = FarmForm(
            instance=farm
        )

    return render(
        request,
        'agriculture/form.html',
        {
            'form': form,
            'title': 'Edit Farm',
            'back_url': 'farm_list',
        }
    )


@login_required
def farm_delete(request, pk):

    farm = get_object_or_404(
        Farm,
        pk=pk
    )

    if request.method == 'POST':

        farm.delete()

        messages.success(
            request,
            'Farm deleted successfully.'
        )

        return redirect('farm_list')

    return render(
        request,
        'agriculture/confirm_delete.html',
        {
            'object': farm,
            'title': 'Delete Farm',
            'back_url': 'farm_list',
        }
    )


# ============================================================
# CROPS
# ============================================================

@login_required
def crop_list(request):

    search = request.GET.get('search', '')

    crops = Crop.objects.select_related(
        'farm'
    ).all().order_by('-id')

    if search:

        crops = crops.filter(
            crop_name__icontains=search
        ) | crops.filter(
            variety__icontains=search
        ) | crops.filter(
            status__icontains=search
        ) | crops.filter(
            farm__farm_name__icontains=search
        )

    return render(
        request,
        'agriculture/list.html',
        {
            'title': 'Crops',
            'items': crops,
            'search': search,
            'add_url': 'crop_create',
            'edit_url': 'crop_update',
            'delete_url': 'crop_delete',
            'type': 'crop',
        }
    )


@login_required
def crop_create(request):

    if request.method == 'POST':

        form = CropForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Crop added successfully.'
            )

            return redirect('crop_list')

    else:
        form = CropForm()

    return render(
        request,
        'agriculture/form.html',
        {
            'form': form,
            'title': 'Add Crop',
            'back_url': 'crop_list',
        }
    )


@login_required
def crop_update(request, pk):

    crop = get_object_or_404(
        Crop,
        pk=pk
    )

    if request.method == 'POST':

        form = CropForm(
            request.POST,
            instance=crop
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Crop updated successfully.'
            )

            return redirect('crop_list')

    else:

        form = CropForm(
            instance=crop
        )

    return render(
        request,
        'agriculture/form.html',
        {
            'form': form,
            'title': 'Edit Crop',
            'back_url': 'crop_list',
        }
    )


@login_required
def crop_delete(request, pk):

    crop = get_object_or_404(
        Crop,
        pk=pk
    )

    if request.method == 'POST':

        crop.delete()

        messages.success(
            request,
            'Crop deleted successfully.'
        )

        return redirect('crop_list')

    return render(
        request,
        'agriculture/confirm_delete.html',
        {
            'object': crop,
            'title': 'Delete Crop',
            'back_url': 'crop_list',
        }
    )


# ============================================================
# LIVESTOCK
# ============================================================

@login_required
def livestock_list(request):

    search = request.GET.get('search', '')

    items = Livestock.objects.select_related(
        'farm'
    ).all().order_by('-id')

    if search:

        items = items.filter(
            animal_type__icontains=search
        ) | items.filter(
            breed__icontains=search
        ) | items.filter(
            farm__farm_name__icontains=search
        )

    return render(
        request,
        'agriculture/list.html',
        {
            'title': 'Livestock',
            'items': items,
            'search': search,
            'add_url': 'livestock_create',
            'edit_url': 'livestock_update',
            'delete_url': 'livestock_delete',
            'type': 'livestock',
        }
    )


@login_required
def livestock_create(request):

    if request.method == 'POST':

        form = LivestockForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Livestock added successfully.'
            )

            return redirect('livestock_list')

    else:
        form = LivestockForm()

    return render(
        request,
        'agriculture/form.html',
        {
            'form': form,
            'title': 'Add Livestock',
            'back_url': 'livestock_list',
        }
    )


@login_required
def livestock_update(request, pk):

    livestock = get_object_or_404(
        Livestock,
        pk=pk
    )

    if request.method == 'POST':

        form = LivestockForm(
            request.POST,
            instance=livestock
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Livestock updated successfully.'
            )

            return redirect('livestock_list')

    else:

        form = LivestockForm(
            instance=livestock
        )

    return render(
        request,
        'agriculture/form.html',
        {
            'form': form,
            'title': 'Edit Livestock',
            'back_url': 'livestock_list',
        }
    )


@login_required
def livestock_delete(request, pk):

    livestock = get_object_or_404(
        Livestock,
        pk=pk
    )

    if request.method == 'POST':

        livestock.delete()

        messages.success(
            request,
            'Livestock deleted successfully.'
        )

        return redirect('livestock_list')

    return render(
        request,
        'agriculture/confirm_delete.html',
        {
            'object': livestock,
            'title': 'Delete Livestock',
            'back_url': 'livestock_list',
        }
    )


# ============================================================
# AGRICULTURAL INPUTS
# ============================================================

@login_required
def input_list(request):

    search = request.GET.get('search', '')

    items = AgricultureInput.objects.select_related(
        'farm'
    ).all().order_by('-id')

    if search:

        items = items.filter(
            input_name__icontains=search
        ) | items.filter(
            input_type__icontains=search
        ) | items.filter(
            farm__farm_name__icontains=search
        )

    return render(
        request,
        'agriculture/list.html',
        {
            'title': 'Agricultural Inputs',
            'items': items,
            'search': search,
            'add_url': 'input_create',
            'edit_url': 'input_update',
            'delete_url': 'input_delete',
            'type': 'input',
        }
    )


@login_required
def input_create(request):

    if request.method == 'POST':

        form = AgricultureInputForm(
            request.POST
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Agricultural input added successfully.'
            )

            return redirect('input_list')

    else:
        form = AgricultureInputForm()

    return render(
        request,
        'agriculture/form.html',
        {
            'form': form,
            'title': 'Add Agricultural Input',
            'back_url': 'input_list',
        }
    )


@login_required
def input_update(request, pk):

    agricultural_input = get_object_or_404(
        AgricultureInput,
        pk=pk
    )

    if request.method == 'POST':

        form = AgricultureInputForm(
            request.POST,
            instance=agricultural_input
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Agricultural input updated successfully.'
            )

            return redirect('input_list')

    else:

        form = AgricultureInputForm(
            instance=agricultural_input
        )

    return render(
        request,
        'agriculture/form.html',
        {
            'form': form,
            'title': 'Edit Agricultural Input',
            'back_url': 'input_list',
        }
    )


@login_required
def input_delete(request, pk):

    agricultural_input = get_object_or_404(
        AgricultureInput,
        pk=pk
    )

    if request.method == 'POST':

        agricultural_input.delete()

        messages.success(
            request,
            'Agricultural input deleted successfully.'
        )

        return redirect('input_list')

    return render(
        request,
        'agriculture/confirm_delete.html',
        {
            'object': agricultural_input,
            'title': 'Delete Agricultural Input',
            'back_url': 'input_list',
        }
    )


# ============================================================
# HARVESTS
# ============================================================

@login_required
def harvest_list(request):

    search = request.GET.get('search', '')

    items = Harvest.objects.select_related(
        'farm',
        'crop'
    ).all().order_by('-id')

    if search:

        items = items.filter(
            crop__crop_name__icontains=search
        ) | items.filter(
            farm__farm_name__icontains=search
        ) | items.filter(
            quality__icontains=search
        ) | items.filter(
            unit__icontains=search
        )

    return render(
        request,
        'agriculture/list.html',
        {
            'title': 'Harvests',
            'items': items,
            'search': search,
            'add_url': 'harvest_create',
            'edit_url': 'harvest_update',
            'delete_url': 'harvest_delete',
            'type': 'harvest',
        }
    )


@login_required
def harvest_create(request):

    if request.method == 'POST':

        form = HarvestForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Harvest added successfully.'
            )

            return redirect('harvest_list')

    else:
        form = HarvestForm()

    return render(
        request,
        'agriculture/form.html',
        {
            'form': form,
            'title': 'Add Harvest',
            'back_url': 'harvest_list',
        }
    )


@login_required
def harvest_update(request, pk):

    harvest = get_object_or_404(
        Harvest,
        pk=pk
    )

    if request.method == 'POST':

        form = HarvestForm(
            request.POST,
            instance=harvest
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Harvest updated successfully.'
            )

            return redirect('harvest_list')

    else:

        form = HarvestForm(
            instance=harvest
        )

    return render(
        request,
        'agriculture/form.html',
        {
            'form': form,
            'title': 'Edit Harvest',
            'back_url': 'harvest_list',
        }
    )


@login_required
def harvest_delete(request, pk):

    harvest = get_object_or_404(
        Harvest,
        pk=pk
    )

    if request.method == 'POST':

        harvest.delete()

        messages.success(
            request,
            'Harvest deleted successfully.'
        )

        return redirect('harvest_list')

    return render(
        request,
        'agriculture/confirm_delete.html',
        {
            'object': harvest,
            'title': 'Delete Harvest',
            'back_url': 'harvest_list',
        }
    )