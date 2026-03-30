# Install Chrome if missing
if (!(Test-Path "C:\Program Files\Google\Chrome\Application\chrome.exe")) {
    Start-Process "ChromeSetup.exe" -ArgumentList "/silent /install" -Wait
}
