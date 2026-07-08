from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Movie
from .form import MovieForm

# Create your views here.

def home(request):
    movie=Movie.objects.all()
    context={
        'movie_list':movie
    }
    return render(request,'index.html',context)

def detail(request,movie_id):
    movie=Movie.objects.get(id=movie_id)
    return render(request,"detail.html",{'movie':movie})

def add_movie(request):
    if request.method=="POST":
        name=request.POST.get('name',)
        desc=request.POST.get('desc',)
        year=request.POST.get('year',)
        img=request.FILES['img']
        movie=Movie(name=name,desc=desc,year=year,img=img)
        movie.save()
        return redirect('/')
    return render(request,'add.html')

def delete(request,movie_id):
    if request.method=='POST':
        movie=Movie.objects.get(id=movie_id)
        movie.delete()
        return redirect('/')
    return render(request,'delete.html')

def update(request, movie_id):
    movie=Movie.objects.get(id=movie_id)

    if request.method=="POST":
        movie.name=request.POST.get('name')
        movie.desc=request.POST.get('desc')
        movie.year=request.POST.get('year')

        #checking image uploded or not
        if 'img' in request.FILES:
            movie.img=request.FILES['img']

        movie.save()

        return redirect('/')
    
    return render(request,'update.html',{'movie':movie})

# def update(request,movie_id):
#     movie=Movie.objects.get(id=movie_id)
#     form=MovieForm(request.POST or None,request.FILES or None,instance=movie)
#     if form.is_valid():
#         form.save()
#         return redirect('/')
#     return render(request,'edit.html',{'form':form,'movie':movie})