from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView
)
from .models import Tarea


class TareaLista(ListView):
    model = Tarea
    template_name = 'tareas/tarea_list.html'
    context_object_name = 'tareas'
    paginate_by = 10

    def get_queryset(self):
        queryset = Tarea.objects.all()
        # Filtro opcional por vigente
        vigente = self.request.GET.get('vigente')
        if vigente == 'true':
            queryset = queryset.filter(vigente=True)
        elif vigente == 'false':
            queryset = queryset.filter(vigente=False)
        return queryset


class TareaDetalle(DetailView):
    model = Tarea
    template_name = 'tareas/tarea_detail.html'
    context_object_name = 'tarea'


class TareaCrear(CreateView):
    model = Tarea
    template_name = 'tareas/tarea_form.html'
    fields = ['titulo', 'descripcion', 'prioridad', 'vigente', 'fecha_limite']
    success_url = reverse_lazy('tareas:tarea_list')


class TareaEditar(UpdateView):
    model = Tarea
    template_name = 'tareas/tarea_form.html'
    fields = ['titulo', 'descripcion', 'prioridad', 'vigente', 'fecha_limite']
    success_url = reverse_lazy('tareas:tarea_list')


class TareaEliminar(DeleteView):
    model = Tarea
    template_name = 'tareas/tarea_confirm_delete.html'
    success_url = reverse_lazy('tareas:tarea_list')