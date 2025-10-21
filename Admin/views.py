from django.shortcuts import render, redirect
from Admin.models import *
from Guest.models import *
# Create your views here.

def district(request):
    district = tbl_district.objects.all()
    if request.method == 'POST':
        district_name = request.POST.get('district_name')
        tbl_district.objects.create(district_name=district_name)
        return redirect('Admin:district')
    else:
        return render(request, 'Admin/District.html', {'district': district})

def place(request):
    place = tbl_place.objects.all()
    district = tbl_district.objects.all()
    if request.method == 'POST':
        place_name = request.POST.get('txt_place')
        district_id = request.POST.get('sel_district')
        district_instance = tbl_district.objects.get(id=district_id)
        tbl_place.objects.create(place_name=place_name, district=district_instance)
        return redirect('Admin:place')
    else:
        return render(request, 'Admin/Place.html', {'place': place, 'district': district})

def deleteplace(request, pid):
    place = tbl_place.objects.get(id=pid).delete()
    return redirect('Admin:place')

def deletedistrict(request, did):
    district = tbl_district.objects.get(id=did).delete()
    return redirect('Admin:district')

def userlist(request):
    users = tbl_user.objects.all()
    return render(request, 'Admin/Userlist.html', {'users': users})