from django.shortcuts import render
from django.views import View
from django.utils import timezone

from .models import TagTitles
from video.models import VideoContent


class HomeView(View):

    def get(self, request):

        tag_names = TagTitles.objects.filter(title__icontains='a')

        videos = VideoContent.objects.filter().order_by('-created_at')

        for video in videos:
            video.days_ago = (timezone.now() - video.created_at).days

        return render(
            request,
            'home.html',
            {
                'tag_names': tag_names,
                'videos': videos
            }
        )