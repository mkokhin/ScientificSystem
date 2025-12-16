from django.shortcuts import render, redirect
from .models import Experiment
from .forms import ExperimentForm

def create_experiment(request):
    if request.method == 'POST':
        form = ExperimentForm(request.POST)
        if form.is_valid():
            experiment = form.save(commit=False)
            experiment.user = request.user
            experiment.save()
            return redirect('experiment-list')
    else:
        form = ExperimentForm()
    return render(request, 'experiments/create.html', {'form': form})

def list_experiments(request):
    experiments = Experiment.objects.filter(user=request.user)
    return render(request, 'experiments/list.html', {'experiments': experiments})

def edit_experiment(request, id):
    experiment = get_object_or_404(Experiment, pk=id, user=request.user)
    if request.method == 'POST':
        form = ExperimentForm(request.POST, instance=experiment)
        if form.is_valid():
            form.save()
            return redirect('experiment-list')
    else:
        form = ExperimentForm(instance=experiment)
    return render(request, 'experiments/edit.html', {'form': form})