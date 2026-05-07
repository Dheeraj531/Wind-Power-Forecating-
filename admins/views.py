# Create your views here.
from django.shortcuts import render, redirect
from django.contrib import messages
from users.models import UserRegistrationModel


# Create your views here.
def AdminLoginCheck(request):
    if request.method == 'POST':
        usrid = request.POST.get('loginid', '').strip()
        pswd = request.POST.get('pswd', '').strip()
        
        print("User ID is = ", usrid)
        print("Password is = ", pswd)
        
        if usrid == 'admin' and pswd == 'admin':
            # Set session variables
            request.session['admin_login'] = True
            request.session['admin_id'] = usrid
            messages.success(request, 'Welcome Admin!')
            return redirect('AdminHome')
        else:
            messages.error(request, 'Invalid Admin ID or Password. Please try again.')
    
    return render(request, 'AdminLogin.html')


def AdminHome(request):
    # Check if admin is logged in
    if not request.session.get('admin_login'):
        messages.error(request, 'Please login first')
        return redirect('AdminLogin')
    
    return render(request, 'admins/AdminHome.html')


def RegisterUsersView(request):
    data = UserRegistrationModel.objects.all()
    return render(request, 'admins/viewregisterusers.html', context={'data': data})




def ActivaUsers(request):
    if request.method == 'GET':
        user_id = request.GET.get('uid')
        
        if user_id:  # Ensure user_id is not None
            status = 'activated'
            print("Activating user with ID =", user_id)
            UserRegistrationModel.objects.filter(id=user_id).update(status=status)

        # Redirect to the view where users are listed after activation
        return redirect('RegisterUsersView')  # Replace with your actual URL name

def DeleteUsers(request):
    if request.method == 'GET':
        user_id = request.GET.get('uid')
        
        if user_id:  # Ensure user_id is not None
            print("Deleting user with ID =", user_id)
            UserRegistrationModel.objects.filter(id=user_id).delete()

        # Redirect to the view where users are listed after deletion
        return redirect('RegisterUsersView')  # Replace with your actual URL name


def AdminHome(request):
    return render(request, 'admins/AdminHome.html')