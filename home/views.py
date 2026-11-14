from django.shortcuts import render
from django.views import View

# Create your views here.
class HomeView(View):
    def get(self,request):
        tag_names =['All','Gaming','News','Music','Podcasts','Live','Camping','FIFA World Cup','Japanese Music','Technology','Computer Hardware', 'Insects']
        return render(request,'home.html',{'tag_names': tag_names})