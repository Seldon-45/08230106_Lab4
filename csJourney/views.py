from django.shortcuts import render # type: ignore
from .models import LearningEntry

def index(request):
    entries = LearningEntry.objects.order_by('-date')
    return render(request, 'csJourney/index.html', {'entries': entries})

def about_me(request):
    profile = {
        'name': 'Chhimi Seldon',
        'student_id': '08230106',
        'course': 'B.Ed in ICT',
        'bio': 'I am passionate about learning and exploring technology.',
    }
    return render(request, 'csJourney/aboutMe.html', {'profile': profile})
