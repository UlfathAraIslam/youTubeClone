from django.shortcuts import render
from django.views import View
from django.utils import timezone

from .models import TagTitles
from video.models import VideoContent


class HomeView(View):

    def get(self, request):

        tag_names = TagTitles.objects.filter(title__icontains='a')

        videos = VideoContent.objects.all().order_by('-created_at')

        now = timezone.now()

        for video in videos:

            difference = now - video.created_at
            days = difference.days

            if days == 0:
                video.days_ago = "Today"

            elif days == 1:
                video.days_ago = "1 day"

            else:
                video.days_ago = f"{days}"

        return render(
            request,
            'home.html',
            {
                'tag_names': tag_names,
                'videos': videos
            }
        )