# Installation script for RDF/SPARQL vs FAISS exploration
# Run this in PowerShell as Administrator for best results

Write-Host "RDF/SPARQL vs FAISS Pipeline Setup" -ForegroundColor Cyan
Write-Host "===================================" -ForegroundColor Cyan

# Check Python installation
Write-Host "`nChecking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>$null
    Write-Host "✓ $pythonVersion found" -ForegroundColor Green
} catch {
    Write-Host "✗ Python not found. Please install Python 3.8+ first." -ForegroundColor Red
    exit 1
}

# Check pip
Write-Host "Checking pip..." -ForegroundColor Yellow
try {
    $pipVersion = pip --version 2>$null
    Write-Host "✓ $pipVersion found" -ForegroundColor Green
} catch {
    Write-Host "✗ pip not found. Please install pip first." -ForegroundColor Red
    exit 1
}

# Install packages
Write-Host "`nInstalling required packages..." -ForegroundColor Yellow
Write-Host "This may take a few minutes..." -ForegroundColor Yellow

$packages = @(
    "pandas>=1.3.0",
    "numpy>=1.21.0", 
    "rdflib>=6.0.0",
    "faiss-cpu>=1.7.0",
    "sentence-transformers>=2.2.0",
    "scikit-learn>=1.0.0"
)

foreach ($package in $packages) {
    Write-Host "Installing $package..." -ForegroundColor Cyan
    pip install $package --quiet
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✓ $package installed successfully" -ForegroundColor Green
    } else {
        Write-Host "✗ Failed to install $package" -ForegroundColor Red
    }
}

Write-Host "`nInstallation complete!" -ForegroundColor Green
Write-Host "Now you can run:" -ForegroundColor Yellow  
Write-Host "  python rdf-exploring.py" -ForegroundColor Cyan
Write-Host "`nFor the basic demo without dependencies:" -ForegroundColor Yellow
Write-Host "  python rdf-demo.py" -ForegroundColor Cyan