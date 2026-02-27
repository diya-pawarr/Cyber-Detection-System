from django.shortcuts import render, redirect
from .models import CrimeReport
from django.contrib.auth.decorators import login_required
from .utils import detect_threat
import folium
from folium.plugins import HeatMap

def home(request):
    return render(request, 'home.html')

def threat_data(request):
    return render(request, 'threat.html')

def learn(request):
    return render(request, 'learn.html')

def dashboard(request):
    return render(request, 'dashboard.html')




# 🔴 STEP 2 WILL BE INSIDE THIS FUNCTION
@login_required
def report_crime(request):
    if request.method == "POST":
        title = request.POST['title']
        description = request.POST['description']
        ip = request.POST['ip']
        location = request.POST['location']
        threat = request.POST['threat']

        # detect severity automatically
        severity = detect_threat(ip)

        # 🟢 STEP 2: ADD COORDINATES HERE
        # For now we use demo coordinates
        lat = 19.07   # Mumbai example
        lng = 72.87

        CrimeReport.objects.create(
            user=request.user,
            title=title,
            description=description,
            ip_address=ip,
            location=location,
            threat_type=threat,
            severity=severity,
            latitude=lat,
            longitude=lng
        )

        return redirect('dashboard')

    return render(request, 'report.html')


# 🔥 HEATMAP VIEW
import folium
from folium.plugins import HeatMap
from django.shortcuts import render
from .models import CrimeReport

def heatmap_view(request):
    m = folium.Map(location=[20, 0], zoom_start=2, tiles="cartodb dark_matter")

    data = []
    reports = CrimeReport.objects.all()

    total = reports.count()
    high = reports.filter(severity="High").count()
    medium = reports.filter(severity="Medium").count()
    low = reports.filter(severity="Low").count()

    for r in reports:
        if r.latitude and r.longitude:
            data.append([r.latitude, r.longitude])

            color = "green"
            if r.severity == "Medium":
                color = "orange"
            if r.severity == "High":
                color = "red"

            folium.CircleMarker(
                location=[r.latitude, r.longitude],
                radius=8,
                popup=f"{r.title} ({r.severity})",
                color=color,
                fill=True
            ).add_to(m)

    if data:
        HeatMap(data, radius=25).add_to(m)

    map_html = m._repr_html_()

    context = {
        "map": map_html,
        "total": total,
        "high": high,
        "medium": medium,
        "low": low
    }

    return render(request, "heatmap.html", context)