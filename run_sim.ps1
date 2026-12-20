param([switch]$Manual, [switch]$Headless, [double]$Duration = 0)
$ErrorActionPreference = 'Stop'
$linuxProject = (& wsl -d Ubuntu-24.04 --exec wslpath -a $PSScriptRoot).Trim()
if ($LASTEXITCODE -ne 0) { throw 'Unable to find this project inside WSL.' }
$launchArguments = @()
if ($Manual) { $launchArguments += 'demo:=false' }
if ($Headless) { $launchArguments += 'gui:=false' }
$launchArguments += ('duration:=' + $Duration.ToString([System.Globalization.CultureInfo]::InvariantCulture))
& wsl -d Ubuntu-24.04 --exec bash "$linuxProject/run_sim.sh" @launchArguments
exit $LASTEXITCODE
