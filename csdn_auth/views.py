from django.shortcuts import render,redirect
from django.http.response import JsonResponse
import string
import random
from django.core.mail import send_mail
from pyexpat.errors import messages
from .models import CaptchaModel
from django.views.decorators.http import require_http_methods
from .forms import RegisterForm, LoginForm
from django.contrib.auth import get_user_model,login,logout
from  django.urls import reverse
from django.contrib.auth.models import User



User = get_user_model()




@require_http_methods(["GET", "POST"])
def csdn_login(request):
    if request.method == 'GET':
        return render(request, 'login.html')
    else:
        form = LoginForm(request.POST)
        if not form.is_valid():
            # 表单验证失败（如邮箱格式错误），返回登录页并显示错误
            return render(request, 'login.html', {'form': form})
        email = form.cleaned_data.get('email')
        password = form.cleaned_data.get('password')
        remember = form.cleaned_data.get('remember')

        user = User.objects.filter(email=email).first()
        if user and user.check_password(password):
            #登录
            login(request,user)
            #判断是否记住我
            if not remember:
                #如果没有点击记住我，那么就设置过期时间为0，即浏览器关闭后就会过期
                request.session.set_expiry(0)
            #如果点击了，那么什么都不做，使用默认两周后过期
            return redirect('/')  #返回根目录
        else:
            # print('邮箱或密码错误！')
            form.add_error(None, '邮箱或密码错误！')
            # return redirect(reverse('csdn_auth:login'))
            return render(request, 'login.html', {'form': form})


def csdn_logout(request):
    logout(request)
    return redirect('/')



@require_http_methods(['GET', 'POST'])
def register(request):
    if request.method == 'GET':
        return render(request, 'register.html')
    else:
        form = RegisterForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('email')
            password = form.cleaned_data.get('password')
            username = form.cleaned_data.get('username')
            User.objects.create_user(username=username, email=email, password=password)
            return redirect(reverse('csdn_auth:login'))  #跳转到登录页面
        else:
            print(form.errors)
            #重新跳转到注册页面
            # return redirect(reverse('csdn_auth:register'))
            return render(request, 'register.html', {'form': form})



def send_email_captcha(request):
    #  ?email=xxx
    email = request.GET.get('email')
    if not email:
        return JsonResponse({'code':400,'message':"必须传递邮箱!"})

    #random.sample(string.digits,4)生成4个随机数字的验证码 如：['1','3','9',''5]
    #是列表形式的   ‘’.join转化为字符串
    captcha = ''.join(random.sample(string.digits,4))
    #存储到数据库中
    CaptchaModel.objects.update_or_create(email=email,defaults={'captcha':captcha})
    print(captcha)
    send_mail('仿CSDN博客验证码',message=f"您的注册验证码是:{captcha}",recipient_list=[email],from_email=None)
    return JsonResponse({'code':200,'message':'邮箱验证码发送成功！'})














