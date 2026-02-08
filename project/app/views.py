from django.shortcuts import render,HttpResponse

# Create your views here.
# def home(request):
#     print('hello')
#     print(request.COOKIES)
#     request.set_cookie('key','aman tyagi')
#     request.set_cookie('email',"amantyagi7024")
#     data=HttpResponse('login.html')
#     data.set_cookie('city','sehore')
#     return data

from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    print("hello")
    print(request.COOKIES)

    # HttpResponse object banao
    response = render(request, 'login.html')

    # Cookies set karo response pe
    response.set_cookie('key', 'aman tyagi')
    response.set_cookie('email', 'amantyagi7024')
    response.set_cookie('city', 'sehore')

    return response
