import subprocess, platform, openpyxl
print("python", platform.python_version())
print("openpyxl", openpyxl.__version__)
SOFFICE = "/downloads/dabi/lo/root/opt/libreoffice26.8/program/soffice"
r = subprocess.run([SOFFICE, "--version"], capture_output=True, text=True)
print(r.stdout.strip())
