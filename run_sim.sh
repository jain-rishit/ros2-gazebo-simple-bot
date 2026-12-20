#!/usr/bin/env bash
set -eo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
if [ ! -f install/setup.bash ]; then
  bash ./build.sh
fi
source ./env.sh
mkdir -p .run
exec 9>.run/simulation.lock
if ! flock -n 9; then
  echo 'This project is already running. Use stop_sim.ps1 first.' >&2
  exit 1
fi
printf '%s\n' "$$" > .run/launcher.pid
setsid ros2 launch simple_robot_sim simulation.launch.py "$@" &
simulation_pid=$!
cleanup() {
  trap - EXIT INT TERM
  if kill -0 "$simulation_pid" 2>/dev/null; then
    kill -INT -- "-$simulation_pid" 2>/dev/null || true
    wait "$simulation_pid" || true
  fi
  if [ "$(cat .run/launcher.pid 2>/dev/null)" = "$$" ]; then
    rm -f -- .run/launcher.pid
  fi
}
trap cleanup EXIT INT TERM
wait "$simulation_pid"
