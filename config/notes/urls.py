from django.urls import path
from . import views

urlpatterns = [
    path('notes/', views.note, name='note-list'),
    path('note/<int:note_id>/', views.retrieve, name='retrieve'),
    path('note/<int:note_id>/update/', views.update, name='update'),
    path('note/<int:note_id>/delete/', views.delete, name='delete'),
    path('note/create/', views.create, name='note-create'),
]