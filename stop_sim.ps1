$ErrorActionPreference = 'Stop'
$linuxProject = (& wsl -d Ubuntu-24.04 --exec wslpath -a $PSScriptRoot).Trim()
if ($LASTEXITCODE -ne 0) { throw 'Unable to find this project inside WSL.' }
& wsl -d Ubuntu-24.04 --exec bash "$linuxProject/stop_sim.sh"
exit $LASTEXITCODE
