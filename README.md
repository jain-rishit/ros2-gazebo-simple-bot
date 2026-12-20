# Simple Bot: ROS 2 + Gazebo

A small blue mobile robot, controlled by a Python ROS 2 node, drives a slow circle in a local Gazebo arena. The orange panel marks its front. All models are included; no online model downloads are required.

Windows project: `C:\Developer\ros2`

Ubuntu / WSL project: `/mnt/c/Developer/ros2`

## Run from Windows PowerShell

```powershell
cd C:\Developer\ros2
.\run_sim.ps1
```

The launcher builds the package on its first run, starts Gazebo with NVIDIA acceleration, connects the ROS bridge, and starts the circle controller. Close the Gazebo window, press Ctrl+C in the launch terminal, or run the following in another PowerShell terminal:

```powershell
C:\Developer\ros2\stop_sim.ps1
```

## Drive with the keyboard

First stop any automatic demo. Start the simulator without the circle controller:

```powershell
.\run_sim.ps1 -Manual
```

In another PowerShell terminal:

```powershell
cd C:\Developer\ros2
.\teleop.ps1
```

Keep the teleop terminal focused. Use `i` to move forward, `j` / `l` to turn, `,` to reverse, and `k` to stop. Ctrl+C exits keyboard control and sends a stop command. Stop the robot before closing its control terminal.

## Run from Ubuntu

```bash
cd /mnt/c/Developer/ros2
bash run_sim.sh
```

Optional launch arguments:

```bash
bash run_sim.sh demo:=false       # keyboard/manual mode
bash run_sim.sh gui:=false        # simulation without the graphics window
bash run_sim.sh duration:=15.0    # drive for 15 simulated seconds, then stop
```

Use `bash stop_sim.sh` to stop this project. To rebuild after editing source files, stop the simulation and run `bash build.sh`.

## ROS topics

In each new Ubuntu terminal, load the project's environment first:

```bash
cd /mnt/c/Developer/ros2
source env.sh
ros2 topic list --no-daemon --spin-time 3
ros2 topic echo /simple_bot/odom nav_msgs/msg/Odometry --once
```

| Topic | ROS message | Purpose |
|---|---|---|
| `/simple_bot/cmd_vel` | `geometry_msgs/msg/Twist` | Linear and angular speed commands |
| `/simple_bot/odom` | `nav_msgs/msg/Odometry` | Wheel-based odometry |
| `/simple_bot/pose` | `geometry_msgs/msg/PoseStamped` | Actual pose in the Gazebo world |
| `/clock` | `rosgraph_msgs/msg/Clock` | Simulation time |
| `/tf` | `tf2_msgs/msg/TFMessage` | Odometry to robot transform |

The project defaults to ROS domain 42, localhost discovery, and its own Gazebo transport partition. `env.sh` and the supplied launchers set these consistently. A ROS_DOMAIN_ID already set by you is preserved.

## Project layout

- `src/simple_robot_sim/models/simple_bot/model.sdf`: chassis, wheels, casters, physics and drive plugin.
- `src/simple_robot_sim/worlds/demo.sdf`: floor, lighting and three stationary objects.
- `src/simple_robot_sim/config/bridge.yaml`: ROS / Gazebo topic connections.
- `src/simple_robot_sim/config/gui.config`: camera and Gazebo window layout.
- `src/simple_robot_sim/simple_robot_sim/drive_demo.py`: the ROS circle controller.
- `src/simple_robot_sim/launch/simulation.launch.py`: the complete simulation launch.

The demo commands 0.25 m/s forward and 0.22 rad/s turning, producing an approximately 1.14 m radius circle. It waits for odometry before moving and publishes zero velocity during a clean controller shutdown. There is no autonomous obstacle avoidance or navigation stack in this starter project.

Prerequisites: Ubuntu 24.04 on WSL 2 with ROS 2 Jazzy Desktop, Gazebo Harmonic, `ros_gz`, `ros-dev-tools`, and `teleop_twist_keyboard` installed. The Windows scripts target a distro named `Ubuntu-24.04`.

`env.sh` selects NVIDIA rendering through Mesa Direct3D 12 when running in WSL. This project was tested with an RTX 4060 Laptop GPU. If you use another GPU, adjust the two graphics environment variables in that file for your machine.

References: [Gazebo differential drive](https://gazebosim.org/docs/harmonic/moving_robot/), [ROS and Gazebo integration](https://gazebosim.org/docs/harmonic/ros2_integration/).
