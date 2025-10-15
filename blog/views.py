from django.shortcuts import render ,redirect
from django.contrib.auth.decorators import login_required
from django.urls import reverse
from django.urls.base import reverse_lazy
from django.views.decorators.http import require_http_methods,require_POST,require_GET
from unicodedata import category

from .models import Blog,BlogComment,BlogCategory
from .forms import PubBlogForm
from django.http.response import JsonResponse
from django.db.models import Q




def index(request):
    blogs = Blog.objects.all()
    return render(request,"index.html",context={"blogs":blogs})

def blog_detail(request, blog_id):
    try:
        blog = Blog.objects.get(pk=blog_id)
        comments = BlogComment.objects.filter(blog=blog)
    except Exception as e:
        blog = None
        comments = []
    return render(request, "blog_detail.html",context={"blog":blog,"comments":comments})




# @login_required(login_url=reverse_lazy('csdn_auth:login'))  #或
@login_required(login_url='/auth/login/')  # 必须登录才能发布博客否则跳转到登录页
@require_http_methods(['GET', 'POST'])
def pub_blog(request):
    if request.method == 'GET':
        categories = BlogCategory.objects.all()
        return render(request, "pub_blog.html",context={'categories':categories})
    else:
        form = PubBlogForm(request.POST)
        if form.is_valid():
            title = form.cleaned_data.get('title')
            content = form.cleaned_data.get('content')
            category_id = form.cleaned_data.get('category')
            blog = Blog.objects.create(title=title,content=content,category_id=category_id,author=request.user)
            return JsonResponse({'code':200,'msg':'博客发布成功！','data':{'blog_id':blog.id}})
        else:
            return JsonResponse({'code':400,'msg':'参数错误！'})


@require_POST
@login_required(login_url='/auth/login/')  # 必须登录才能评论否则跳转到登录页

def pub_comment(request):
    blog_id = request.POST.get('blog_id')
    content = request.POST.get('content')
    BlogComment.objects.create(blog_id=blog_id,content=content,author=request.user)
    #重新加载博客详请页
    return redirect(reverse('blog:blog_detail',kwargs={'blog_id':blog_id}))

@require_GET
def search(request):
    # 获取查询参数 a 的值（默认 None，可设置默认值）
     q = request.GET.get('q')  #  /search?q==xxxx
     # 从博客的标题和内容中查找含有q关键字的博客
     blogs = Blog.objects.filter(Q(title__icontains=q) | Q(content__icontains=q))
     return render(request,"index.html",context={'blogs':blogs})



