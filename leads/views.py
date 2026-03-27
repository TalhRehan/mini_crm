from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.contrib import messages
from django.core.paginator import Paginator
from .models import Lead, Note
from .forms import LeadForm, NoteForm


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def dashboard(request):
    stats = {
        'total':     Lead.objects.count(),
        'new':       Lead.objects.filter(status='new').count(),
        'contacted': Lead.objects.filter(status='contacted').count(),
        'qualified': Lead.objects.filter(status='qualified').count(),
        'closed':    Lead.objects.filter(status='closed').count(),
        'lost':      Lead.objects.filter(status='lost').count(),
    }
    recent_leads = Lead.objects.select_related('assigned_to')[:5]
    return render(request, 'dashboard.html', {'stats': stats, 'recent_leads': recent_leads})


@login_required
def lead_list(request):
    qs = Lead.objects.select_related('assigned_to').all()

    status    = request.GET.get('status', '').strip()
    source    = request.GET.get('source', '').strip()
    date_from = request.GET.get('date_from', '').strip()
    date_to   = request.GET.get('date_to', '').strip()
    search    = request.GET.get('search', '').strip()

    if status:
        qs = qs.filter(status=status)
    if source:
        qs = qs.filter(source__icontains=source)
    if date_from:
        qs = qs.filter(created_at__date__gte=date_from)
    if date_to:
        qs = qs.filter(created_at__date__lte=date_to)
    if search:
        qs = qs.filter(full_name__icontains=search) | \
             qs.filter(email__icontains=search) | \
             qs.filter(phone__icontains=search)

    paginator = Paginator(qs, 25)
    leads = paginator.get_page(request.GET.get('page'))

    filters = {
        'status': status, 'source': source,
        'date_from': date_from, 'date_to': date_to, 'search': search,
    }

    return render(request, 'leads/lead_list.html', {
        'leads': leads,
        'filters': filters,
        'status_choices': Lead.STATUS_CHOICES,
    })


@login_required
def lead_add(request):
    form = LeadForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Lead added successfully.')
        return redirect('lead_list')
    return render(request, 'leads/lead_form.html', {'form': form, 'title': 'Add Lead'})


@login_required
def lead_detail(request, pk):
    lead = get_object_or_404(Lead, pk=pk)
    notes = lead.notes.select_related('author').all()
    note_form = NoteForm()

    if request.method == 'POST':
        note_form = NoteForm(request.POST)
        if note_form.is_valid():
            note = note_form.save(commit=False)
            note.lead = lead
            note.author = request.user
            note.save()
            messages.success(request, 'Note added.')
            return redirect('lead_detail', pk=pk)

    return render(request, 'leads/lead_detail.html', {
        'lead': lead,
        'notes': notes,
        'note_form': note_form,
    })


@login_required
def note_delete(request, pk):
    note = get_object_or_404(Note, pk=pk)
    lead_pk = note.lead.pk
    if request.method == 'POST':
        note.delete()
        messages.success(request, 'Note deleted.')
    return redirect('lead_detail', pk=lead_pk)


@login_required
def lead_edit(request, pk):
    lead = get_object_or_404(Lead, pk=pk)
    form = LeadForm(request.POST or None, instance=lead)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Lead updated successfully.')
        return redirect('lead_detail', pk=pk)
    return render(request, 'leads/lead_form.html', {'form': form, 'title': 'Edit Lead', 'lead': lead})


@login_required
def lead_delete(request, pk):
    lead = get_object_or_404(Lead, pk=pk)
    if request.method == 'POST':
        lead.delete()
        messages.success(request, 'Lead deleted.')
        return redirect('lead_list')
    return render(request, 'leads/lead_confirm_delete.html', {'lead': lead})