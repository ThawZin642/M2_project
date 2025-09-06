from django.shortcuts import render
from .models import *
from django.contrib import messages
# Create your views here.

def HomePage(request):
    banner = BannerModel.objects.all()[:1]
    about  = AboutModel.objects.all()
    aboutdesign = AboutDesignModel.objects.all()
    aboutservice = AboutServiceModel.objects.all()
    service = ServiceModel.objects.all()
    servicesection = ServiceSectionModel.objects.all()
    resume = ResumeModel.objects.all()
    education = EducationModel.objects.all()
    experience = ExperienceModel.objects.all()
    contact = ContactModel.objects.all()
    contactinfo = ContactInfoModel.objects.all()

    context = {
      'banner' : banner,
      'about'  : about,
      'aboutdesign'  : aboutdesign,
      'aboutservice' : aboutservice,
      'service' : service,
      'servicesection' : servicesection,
      'resume' : resume,
      'education' : education,
      'experience' : experience,
      'contact' : contact,
      'contactinfo' : contactinfo,
    
     
    }
    return render (request, 'index.html',context)


def contact_view(request):
    if request.method == 'POST':
        ContactInfoModel.objects.create(
            name=request.POST.get('name'),
            phone=request.POST.get('phone'),
            email=request.POST.get('email'),
            subject=request.POST.get('subject'),
        )  
    success = True
    
    return render(request, 'index.html', {'success': success})

