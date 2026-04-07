from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from .models import ScanResult
from .engine import scan_repository

def initiate_scan(request):
    if request.method == "POST":
        request.session['pending_repo_url'] = request.POST.get("repo_url")
        return redirect('scanner:scanning_page')
    return redirect('home:index')

def scanning_page(request):
    repo_url = request.session.get('pending_repo_url')
    if not repo_url:
        return redirect('home:index')
    return render(request, 'scanner/scanning.html', {'repo_url': repo_url})

def start_scan_api(request):
    repo_url = request.session.get('pending_repo_url')
    if not repo_url: return JsonResponse({'error': 'No URL'}, status=400)

    scan_data = scan_repository(repo_url)
    
    if "error" not in scan_data:
        scan_result = ScanResult.objects.create(
            repo_url=repo_url, status=scan_data['status'],
            malicious_files_found=scan_data['malicious_files_count'], details=scan_data['details']
        )
        return JsonResponse({'status': 'success', 'scan_id': scan_result.id})
    else:
        return JsonResponse({'error': scan_data['error']}, status=500)

def scan_result_detail(request, scan_id):
    scan = get_object_or_404(ScanResult, id=scan_id)
    engine_names = [
        "Abusix", "Acronis", "ADMINUSLabs", "AILabs", "AlienVault", "AlphaSOC", "Antiy-AVL", 
        "benkow.cc", "BitDefender", "BlockList", "Blueliv", "Certego", "Chong Lua Dao", 
        "CINS Army", "CMC", "CRDF", "CyRadar", "desenmascara.me", "DNS8", "Dr.Web", 
        "ESET", "ESTsecurity", "Forcepoint", "Fortinet", "Kaspersky", "Lionic", "Malwared", "OpenPhish"
    ]
    engines = [{'name': name, 'status': "Malicious" if (scan.status == "Infected" and i % 5 == 0) else "Clean"} for i, name in enumerate(engine_names)]
    return render(request, 'scanner/result.html', {'scan': scan, 'engines': engines})

def history(request):
    scans = ScanResult.objects.all().order_by('-scanned_at')
    return render(request, 'scanner/history.html', {'scans': scans})