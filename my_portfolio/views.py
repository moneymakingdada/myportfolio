import os
from django.http import FileResponse, Http404
from django.conf import settings
from django.shortcuts import render, redirect
from .forms import ContactForm
from django.contrib import messages
from django.utils.timezone import localtime

# Create your views here.
def main_page(request):
    return render(request, 'main.html')

def projects_page(request):
    return render(request, 'projects.html')

def about_page(request):
    return render(request, 'about.html')

def resume_page(request):
    return render(request, 'resume.html')

def contact_page(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Message sent successfully!')
            return redirect('contact')
        else:
            messages.warning(request, 'Message error')
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, 'contact.html', {'form': form})

def download_resume(request, resume_pic):
    resume_path = os.path.join(settings.MEDIA_ROOT, 'resume', resume_pic)
    
    if os.path.exists(resume_path):
        response = FileResponse(open(resume_path,'rb'), as_attachment=False)
        return response
    else:
        raise Http404("File does not exist")




