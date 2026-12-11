$ErrorActionPreference = "Stop"
Push-Location $PSScriptRoot
try {
    $buildSteps = @(
        "build_trade_category_dataset.py",
        "analyze_trade_categories.py",
        "build_ieee_report.py",
        "build_ieee_pdf.py",
        "test_app_smoke.py"
    )
    foreach ($buildStep in $buildSteps) {
        Write-Host "Running $buildStep"
        & python $buildStep
        if ($LASTEXITCODE -ne 0) {
            throw "$buildStep failed. Install requirements.txt and check the error above."
        }
    }
    Write-Host "Project rebuild completed successfully."
} finally {
    Pop-Location
}
