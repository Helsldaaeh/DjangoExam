from django.http import HttpRequest, HttpResponse, HttpResponseRedirect, HttpResponseForbidden
from django.shortcuts import render, redirect, get_object_or_404 
from django.contrib.auth.decorators import login_required
from .forms import NoteForm
from .models import Note

def note(request: HttpRequest) -> HttpResponse:
    notes = Note.objects.all()
    return render(request, 'common/allNotes.html', {'title': 'Notes', 'notes': notes})

@login_required
def create(request: HttpRequest) -> HttpResponseRedirect | HttpResponse:
    if request.method == 'POST':
        form = NoteForm(request.POST)
        if form.is_valid():
            note = form.save(commit=False)
            note.author = request.user
            note.save()
            return redirect('note-list')
        else:
            return render(request, 'common/create_note.html', {'form': form, 'error': 'Все поля обязательные'})
    
    form = NoteForm()
    return render(request, 'common/create_note.html', {'form': form})

def retrieve(request: HttpRequest, note_id: int) -> HttpResponse:
    note = get_object_or_404(Note, pk=note_id)
    return render(request, 'common/retrieve.html', {'note': note})

@login_required
def update(request: HttpRequest, note_id: int) -> HttpResponse:
    note = get_object_or_404(Note, id=note_id)
    
    if note.author != request.user:
        return HttpResponseForbidden('Вы не имеете права')
    
    if request.method == 'POST':
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            return redirect('note-list')
    else:
        form = NoteForm(instance=note)
    
    return render(request, 'common/update.html', {'form': form, 'note': note})

@login_required
def delete(request: HttpRequest, note_id: int) -> HttpResponse:
    note = get_object_or_404(Note, id=note_id)

    if note.author != request.user:
        return HttpResponseForbidden('Вы не имеете права')

    if request.method == 'POST':
        note.delete()
        return redirect('note-list')
    
    return render(request, 'common/delete.html', {'note': note})