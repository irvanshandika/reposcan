import requests
import re
from urllib.parse import urlparse

SUSPICIOUS_PATTERNS = [
    r"eval\(", r"exec\(", r"base64\.b64decode", 
    r"os\.system", r"subprocess\.Popen", r"Crypto\.Cipher"
]

def parse_github_url(url):
    path = urlparse(url).path.strip('/')
    parts = path.split('/')
    if len(parts) >= 2: return parts[0], parts[1]
    return None, None

def scan_repository(repo_url):
    owner, repo = parse_github_url(repo_url)
    if not owner or not repo:
        return {"error": "URL GitHub tidak valid."}

    api_url = f"https://api.github.com/repos/{owner}/{repo}/contents"
    response = requests.get(api_url)
    
    if response.status_code != 200:
        return {"error": "Gagal mengakses repositori. Pastikan repo bersifat publik."}

    files = response.json()
    findings = []

    for file in files:
        if file['type'] == 'file' and file['name'].endswith(('.py', '.js', '.sh', '.php')):
            file_content = requests.get(file['download_url']).text
            for pattern in SUSPICIOUS_PATTERNS:
                if re.search(pattern, file_content):
                    findings.append({"file": file['name'], "issue": f"Ditemukan: {pattern}"})

    return {
        "status": "Infected" if findings else "Clean",
        "malicious_files_count": len(findings),
        "details": findings
    }