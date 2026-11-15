from django.shortcuts import render
from django.views import View
from .models import TagTitles
from video.models import VideoContent

# Create your views here.
class HomeView(View):
    def get(self,request):
        tag_names = TagTitles.objects.filter(title__icontains='a')

        videos = VideoContent.objects.all().order_by('uploaded_time')

        return render(
            request,
            'home.html',
            {
                'top_button_names': tag_names, 
                'videos': videos
            }
        )