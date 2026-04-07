from django.db import models

class ScanResult(models.Model):
    repo_url = models.URLField(max_length=255)
    status = models.CharField(max_length=50, default="Scanning")
    malicious_files_found = models.IntegerField(default=0)
    details = models.JSONField(default=dict)
    scanned_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.repo_url} - {self.status}"