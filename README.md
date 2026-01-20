# Autonomous Service Robot (ROS 2 Humble)

![ROS 2](https://img.shields.io/badge/ROS2-Humble-blue)
![Language](https://img.shields.io/badge/Language-Python-green)
![Simulation](https://img.shields.io/badge/Simulation-Gazebo-orange)

An autonomous mobile robot simulation developed using ROS 2 Humble and the Navigation2 stack. This project features a custom domestic environment where a service robot (TurtleBot3) performs autonomous patrol missions based on user input.

The system integrates SLAM maps, global/local path planning, and a custom Python commander node to manage navigation tasks.

## Key Features

- **Custom Simulation World:** A fully furnished home environment created in Gazebo.
- **Autonomous Navigation:** Uses the Nav2 stack for obstacle avoidance and path planning.
- **Interactive Command Node:** A Python-based CLI tool allowing users to dispatch the robot to specific locations (e.g., Fridge, Cupboards, Desk).
- **Robust Error Handling:** Includes automated costmap clearing and recovery behaviors.

## Prerequisites

Before running this package, ensure you have the following installed on Ubuntu 22.04:

- **ROS 2 Humble Hawksbill** (Desktop Full Install)
- **Gazebo Simulator**
- **Navigation2 Stack**:
  sudo apt install ros-humble-navigation2 ros-humble-nav2-bringup
- **TurtleBot3 Packages**:
  sudo apt install ros-humble-turtlebot3\*

## Installation

1. Create a ROS 2 Workspace (if you haven't already):
   mkdir -p ~/ros2_ws/src
   cd ~/ros2_ws/src

2. Clone the Repository:
   git clone https://github.com/YOUR_USERNAME/autonomous_service_robot.git

3. Install Dependencies:
   cd ~/ros2_ws
   rosdep install --from-paths src -y --ignore-src

4. Build the Package:
   cd ~/ros2_ws
   colcon build --symlink-install
   source install/setup.bash

5. Set Environment Variables:
   Add the TurtleBot3 model to your terminal session (or .bashrc):
   export TURTLEBOT3_MODEL=waffle_pi

## Usage

To run the full simulation, you will need 3 separate terminals.

### Terminal 1: Launch the Simulation

Loads the custom house environment and spawns the robot.

source ~/ros2_ws/install/setup.bash
export TURTLEBOT3_MODEL=waffle_pi
ros2 launch autonomous_service_robot world.launch.py

### Terminal 2: Launch Navigation

Loads the map and starts the Nav2 stack (AMCL, Costmaps, Planner).

source ~/ros2_ws/install/setup.bash
export TURTLEBOT3_MODEL=waffle_pi
ros2 launch turtlebot3_navigation2 navigation2.launch.py use_sim_time:=True map:=$(ros2 pkg prefix autonomous_service_robot)/share/autonomous_service_robot/maps/final_map.yaml

(Wait until you see the map and robot in RViz.)

### Terminal 3: Run the Patrol Commander

Starts the interactive Python node to control the robot.

source ~/ros2_ws/install/setup.bash
ros2 run autonomous_service_robot patrol_node

Follow the on-screen menu:

--- MISSION MENU ---
Where should I go first?
1: Fridge
2: Cupboards

## Troubleshooting

- **"No executable found"**:
  Ensure you sourced the workspace: source install/setup.bash.
  If using a fresh clone, make sure to build using colcon build --symlink-install.

- **Robot spins but doesn't move**:
  Check Terminal 2 for "Costmap" errors. If the robot is stuck in an obstacle, the script automatically attempts to clear costmaps, but manual repositioning in Gazebo may be required.

## License

This project is licensed under the MIT License.
