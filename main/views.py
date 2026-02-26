from django.shortcuts import render, redirect
from .models import CrimeReport
import folium
from .utils import detect_threat
from django.contrib.auth.decorators import login_required

def home(request):
    return render(request, 'home.html')

@login_required
def dashboard(request):
    reports = CrimeReport.objects.all()
    return render(request, 'dashboard.html', {'reports': reports})

@login_required
def report_crime(request):
    if request.method == "POST":
        title = request.POST['title']
        description = request.POST['description']
        ip = request.POST['ip']
        location = request.POST['location']
        threat = request.POST['threat']
        severity = request.POST['severity']

        CrimeReport.objects.create(
            user=request.user,
            title=title,
            description=description,
            ip_address=ip,
            location=location,
            threat_type=threat,
            severity=severity
        )

        return redirect('dashboard')

    return render(request, 'report.html')



def heatmap(request):
    map = folium.Map(location=[20,0], zoom_start=2)

    reports = CrimeReport.objects.all()

    for r in reports:
        folium.Marker(
            [20, 78],  # demo location
            popup=r.title
        ).add_to(map)

    map_html = map._repr_html_()
    return render(request, 'heatmap.html', {'map': map_html})


@login_required
def report_crime(request):
    if request.method == "POST":
        title = request.POST['title']
        description = request.POST['description']
        ip = request.POST['ip']
        location = request.POST['location']
        threat = request.POST['threat']

        # 👇 detection happens here
        severity = detect_threat(ip)

        CrimeReport.objects.create(
            user=request.user,
            title=title,
            description=description,
            ip_address=ip,
            location=location,
            threat_type=threat,
            severity=severity
        )

        return redirect('dashboard')

    return render(request, 'report.html')

import folium
from folium.plugins import HeatMap
from django.shortcuts import render
from .models import CrimeReport

def heatmap_view(request):
    # create map
    m = folium.Map(location=[20, 78], zoom_start=4)

    data = []
    reports = CrimeReport.objects.all()

    for r in reports:
        # demo coordinates
        lat = 20
        lng = 78
        data.append([lat, lng])

    if data:
        HeatMap(data).add_to(m)

    map_html = m._repr_html_()
    return render(request, "heatmap.html", {"map": map_html})
