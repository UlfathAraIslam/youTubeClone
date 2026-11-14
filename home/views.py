from django.shortcuts import render
from django.views import View
from .models import TagTitles

# Create your views here.
class HomeView(View):
    def get(self,request):
        tag_names = TagTitles.objects.filter(title__icontains='a')
        return render(request,'home.html',{'top_button_names': tag_names})