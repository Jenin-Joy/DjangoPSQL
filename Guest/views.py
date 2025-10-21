from django.shortcuts import render,redirect
from Guest.models import *
from Admin.models import tbl_district
# Create your views here.

def user(request):
    district = tbl_district.objects.all()
    if request.method == 'POST':
        place_id = request.POST.get('sel_place')
        place_instance = tbl_place.objects.get(id=place_id)
        user_name = request.POST.get('txt_name')
        user_email = request.POST.get('txt_email')
        user_password = request.POST.get('txt_password')
        user_photo = request.FILES['txt_photo']
        tbl_user.objects.create(place=place_instance, user_name=user_name, user_email=user_email, user_password=user_password, user_photo=user_photo)
        return redirect('Guest:user')
    else:
        return render(request, 'Guest/User.html', {'district': district})

def ajaxplace(request):
    district_id = request.GET.get('did')
    places = tbl_place.objects.filter(district=district_id)
    return render(request, 'Guest/Ajaxplace.html', {'places': places})

def login(request):
    if request.method == 'POST':
        usercount = tbl_user.objects.filter(user_email=request.POST.get('txt_email'), user_password=request.POST.get('txt_password')).count()
        if usercount > 0:
            user = tbl_user.objects.get(user_email=request.POST.get('txt_email'), user_password=request.POST.get('txt_password'))
            request.session['uid'] = user.id
            return redirect('User:home')
        else:
            return render(request, 'Guest/Login.html', {'msg': 'Invalid Email or Password'})
    else:
        return render(request, 'Guest/Login.html')