#!/usr/bin/env bash
set -eo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
python3 - <<'PY'
from pathlib import Path
import os
import signal

pid_file = Path('.run/launcher.pid')
if not pid_file.exists():
    print('The simulation is not running.')
    raise SystemExit(0)
pid = int(pid_file.read_text().strip())
process_dir = Path('/proc') / str(pid)
if not process_dir.exists():
    print('The simulation has already stopped.')
    raise SystemExit(0)
arguments = (process_dir / 'cmdline').read_bytes().split(b'\0')
if not any(argument.endswith(b'/run_sim.sh') or argument == b'./run_sim.sh' for argument in arguments):
    raise SystemExit('PID belongs to another command; it has not been stopped.')
if (process_dir / 'cwd').resolve() != Path.cwd().resolve():
    raise SystemExit('PID belongs to another project; it has not been stopped.')
os.kill(pid, signal.SIGTERM)
print('Requested a clean shutdown of this robot simulation.')
PY
