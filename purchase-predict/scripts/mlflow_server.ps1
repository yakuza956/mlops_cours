# Serveur MLflow : évite l'erreur FieldDescriptor / UPB (protobuf 5+ sur Windows).
# Usage : depuis l'explorateur ou PowerShell : .\scripts\mlflow_server.ps1
$env:PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION = "python"
Set-Location (Split-Path $PSScriptRoot -Parent)
uv run mlflow server --default-artifact-root ./mlruns
