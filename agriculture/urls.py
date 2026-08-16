from django.urls import path

from . import views


urlpatterns = [

    # Dashboard
    path(
        '',
        views.dashboard,
        name='dashboard'
    ),

    # Login
    path(
        'login/',
        views.login_view,
        name='login'
    ),

    path(
        'logout/',
        views.logout_view,
        name='logout'
    ),

    # Farmers
    path(
        'farmers/',
        views.farmer_list,
        name='farmer_list'
    ),

    path(
        'farmers/add/',
        views.farmer_create,
        name='farmer_create'
    ),

    path(
        'farmers/<int:pk>/edit/',
        views.farmer_update,
        name='farmer_update'
    ),

    path(
        'farmers/<int:pk>/delete/',
        views.farmer_delete,
        name='farmer_delete'
    ),

    # Farms
    path(
        'farms/',
        views.farm_list,
        name='farm_list'
    ),

    path(
        'farms/add/',
        views.farm_create,
        name='farm_create'
    ),

    path(
        'farms/<int:pk>/edit/',
        views.farm_update,
        name='farm_update'
    ),

    path(
        'farms/<int:pk>/delete/',
        views.farm_delete,
        name='farm_delete'
    ),

    # Crops
    path(
        'crops/',
        views.crop_list,
        name='crop_list'
    ),

    path(
        'crops/add/',
        views.crop_create,
        name='crop_create'
    ),

    path(
        'crops/<int:pk>/edit/',
        views.crop_update,
        name='crop_update'
    ),

    path(
        'crops/<int:pk>/delete/',
        views.crop_delete,
        name='crop_delete'
    ),

    # Livestock
    path(
        'livestock/',
        views.livestock_list,
        name='livestock_list'
    ),

    path(
        'livestock/add/',
        views.livestock_create,
        name='livestock_create'
    ),

    path(
        'livestock/<int:pk>/edit/',
        views.livestock_update,
        name='livestock_update'
    ),

    path(
        'livestock/<int:pk>/delete/',
        views.livestock_delete,
        name='livestock_delete'
    ),

    # Agricultural Inputs
    path(
        'inputs/',
        views.input_list,
        name='input_list'
    ),

    path(
        'inputs/add/',
        views.input_create,
        name='input_create'
    ),

    path(
        'inputs/<int:pk>/edit/',
        views.input_update,
        name='input_update'
    ),

    path(
        'inputs/<int:pk>/delete/',
        views.input_delete,
        name='input_delete'
    ),

    # Harvests
    path(
        'harvests/',
        views.harvest_list,
        name='harvest_list'
    ),

    path(
        'harvests/add/',
        views.harvest_create,
        name='harvest_create'
    ),

    path(
        'harvests/<int:pk>/edit/',
        views.harvest_update,
        name='harvest_update'
    ),

    path(
        'harvests/<int:pk>/delete/',
        views.harvest_delete,
        name='harvest_delete'
    ),
]