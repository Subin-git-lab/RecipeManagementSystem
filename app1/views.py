from django.shortcuts import render,redirect, get_object_or_404
from django.views import View
from django.contrib.auth.forms import UserCreationForm
from app1.forms import SignUpForm, LoginForm
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout

from app1.forms import RecipeForm

from app1.models import Recipe, Review


class Home(View):
    def get(self, request):
        return render(request, 'home.html')

class Register(View):
    def post(self, request):
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
        return render(request, 'register.html', context={'form':form})
    def get(self,request):
        form=SignUpForm()
        context = {'form':form}
        return render(request, 'register.html', context)

class Login(View):
    def post(self, request):
        form = LoginForm(request.POST)
        if form.is_valid():
            data=form.cleaned_data
            u=data['username']
            p=data['password']
            user=authenticate(username=u,password=p)
            if user:
                login(request, user)
                return redirect('viewrecipe')
            else:
                messages.error(request,'Username or Password is incorrect')
                return redirect('login')
    def get(self,request):
        form=LoginForm()
        context = {'form':form}
        return render(request, 'login.html', context)

class Logout(View):
    def get(self,request):
        logout(request)
        return redirect('login')

class Addrecipe(View):
    def post(self,request):
        form = RecipeForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('addrecipe')
        return render(request,'addrecipe.html',context={'form':form})
    def get(self,request):
        form= RecipeForm()
        context = {'form':form}
        return render(request, 'addrecipe.html', context)

class Viewrecipe(View):
    def get(self, request):
        r=Recipe.objects.all()
        print(r)
        context = {'r':r}
        return render(request, 'viewrecipe.html', context)

class Recipedetail(View):
    def post(self, request, id):
        if not request.user.is_authenticated:
            return redirect('login')

        recipe = get_object_or_404(Recipe, id=id)

        comment = request.POST.get('comment')
        rating = request.POST.get('rating')

        Review.objects.create(
            recipe=recipe,
            user=request.user,
            comment=comment,
            rating=rating
        )

        return redirect('recipedetail', id=id)
    def get(self, request,id):
        u=request.user
        recipe = get_object_or_404(Recipe, id=id)
        context = {'recipe':recipe}
        return render(request, 'recipedetail.html', context)