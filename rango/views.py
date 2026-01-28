from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse('<h1>Rango says hey there partner!</h1>'
                        '<p><a href="/rango/about/">About Rango</a></p>'
                        )

def about(request):
    return HttpResponse('<h1>About Rango</h1>'
                        '<p>Rango says this is the about page.</p>'
                        '<p><a href="/rango/">Back to Home</a></p>'
                        )
