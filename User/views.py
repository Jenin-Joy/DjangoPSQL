from django.shortcuts import render, redirect
from Guest.models import tbl_user
# Create your views here.

def home(request):
    return render(request, 'User/Home.html')

def profile(request):
    user = tbl_user.objects.get(id=request.session['uid'])
    return render(request, 'User/Profile.html', {'user': user})

def editprofile(request):
    user = tbl_user.objects.get(id=request.session['uid'])
    if request.method == 'POST':
        user.user_name = request.POST.get('txt_name')
        user.user_email = request.POST.get('txt_email')
        user.save()
        return redirect('User:profile')
    else:
        return render(request, 'User/Editprofile.html', {'user': user})

def change_password(request):
    user = tbl_user.objects.get(id=request.session['uid'])
    if request.method == 'POST':
        current_password = request.POST.get('txt_old_password')
        new_password = request.POST.get('txt_new_password')
        confirm_password = request.POST.get('txt_confirm_password')
        if user.user_password == current_password:
            if new_password == confirm_password:
                user.user_password = new_password
                user.save()
                return redirect('User:profile')
            else:
                return render(request, 'User/Changepassword.html', {'msg': 'New password and confirm password do not match'})
        else:
            return render(request, 'User/Changepassword.html', {'msg': 'Current password is incorrect'})
    return render(request, 'User/Changepassword.html')