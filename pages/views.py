from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import TemplateView, ListView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils.decorators import method_decorator
from .models import Page
from .forms import PageForm


class HomeView(TemplateView):
    """Vista de inicio - CBV con TemplateView"""
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['latest_pages'] = Page.objects.all()[:3]
        return context


class AboutView(TemplateView):
    """Vista Acerca de mí - CBV con TemplateView"""
    template_name = 'about.html'


class PageListView(ListView):
    """Vista de listado de páginas - CBV con ListView + LoginRequiredMixin para crear"""
    model = Page
    template_name = 'pages/list.html'
    context_object_name = 'pages'
    paginate_by = 6

    def get_queryset(self):
        queryset = Page.objects.all()
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(title__icontains=query) | queryset.filter(subtitle__icontains=query)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q', '')
        return context


class PageDetailView(DetailView):
    """Vista de detalle de una página"""
    model = Page
    template_name = 'pages/detail.html'
    context_object_name = 'page'


@method_decorator(login_required, name='dispatch')
class PageCreateView(LoginRequiredMixin, TemplateView):
    """Vista de creación - CBV con Mixin de login"""
    template_name = 'pages/form.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = PageForm()
        context['action'] = 'Crear'
        return context

    def post(self, request, *args, **kwargs):
        form = PageForm(request.POST, request.FILES)
        if form.is_valid():
            page = form.save(commit=False)
            page.author = request.user
            page.save()
            messages.success(request, '¡Artículo creado exitosamente!')
            return redirect('pages:detail', pk=page.pk)
        return render(request, self.template_name, {'form': form, 'action': 'Crear'})


@login_required
def page_update(request, pk):
    """Vista de edición - view función con decorador login_required"""
    page = get_object_or_404(Page, pk=pk)
    if page.author != request.user and not request.user.is_superuser:
        messages.error(request, 'No tenés permiso para editar este artículo.')
        return redirect('pages:detail', pk=pk)

    if request.method == 'POST':
        form = PageForm(request.POST, request.FILES, instance=page)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Artículo actualizado exitosamente!')
            return redirect('pages:detail', pk=page.pk)
    else:
        form = PageForm(instance=page)
    return render(request, 'pages/form.html', {'form': form, 'action': 'Editar', 'page': page})


@login_required
def page_delete(request, pk):
    """Vista de borrado con decorador"""
    page = get_object_or_404(Page, pk=pk)
    if page.author != request.user and not request.user.is_superuser:
        messages.error(request, 'No tenés permiso para eliminar este artículo.')
        return redirect('pages:detail', pk=pk)

    if request.method == 'POST':
        page.delete()
        messages.success(request, 'Artículo eliminado.')
        return redirect('pages:list')
    return render(request, 'pages/confirm_delete.html', {'page': page})
