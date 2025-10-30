from django.shortcuts import render,get_object_or_404
from django.http import HttpResponse,HttpResponseRedirect
from . forms import PlikForm
from . models import Plik
from django.urls import reverse



def uploadplik(request):
    if request.method=="POST":
        form=PlikForm(request.POST,request.FILES)
        if form.is_valid():
            
            instance=form.save()
            id=instance.id
            handle_file(id)
            return HttpResponseRedirect(reverse("render_file",args=[id]))
    else:
        form=PlikForm()
    return render(request,'pes_app/index.html',{"form":form})


def handle_file(id):
    file=get_object_or_404(Plik,id=id)
    with open(file.media.path,'r+') as f:
        data=f.read()
    #print('przed',przed)
    for line in data.splitlines():
        for word in line.split():
            if len(word)>3:
                word_new=change(word)
                data=data.replace(word,word_new)
                print(word_new)
    with open(file.media.path,'w') as f:
        f.write(data)
    


def change(word):
    
    word=list(word)
    print(word, 'przed')
    word_copy=word.copy()
    #breakpoint()

    for i in range(len(word)):
            if i==(len(word)-2):
                word[i]=word_copy[1]
                break
            word[i+1]=word_copy[i+2]
    print(word,' po')
    return ''.join(word)

def render_file(request,id):
    file=get_object_or_404(Plik,id=id)
    with open(file.media.path,'r+') as f:
        data=f.read()
        f.close
    return render(request,"pes_app/render_file.html",{"file":data})


