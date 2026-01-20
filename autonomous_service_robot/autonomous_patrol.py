#! /usr/bin/env python3
import math
import os
import time

import rclpy
from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult

# Convert Degrees to ROS Rotation


def create_pose(navigator, x, y, theta_degrees):
    pose = PoseStamped()
    pose.header.frame_id = "map"
    pose.header.stamp.sec = 0
    pose.header.stamp.nanosec = 0
    pose.pose.position.x = x
    pose.pose.position.y = y
    theta_rad = math.radians(theta_degrees)
    pose.pose.orientation.x = 0.0
    pose.pose.orientation.y = 0.0
    pose.pose.orientation.z = math.sin(theta_rad / 2)
    pose.pose.orientation.w = math.cos(theta_rad / 2)
    return pose


def main():
    rclpy.init()
    navigator = BasicNavigator()

    locations = {
        "robot_home": {"x": 0.0, "y": 0.0, "theta": 0.0},  # Start
        "bedside_desk": {"x": 2.75, "y": 1.50, "theta": 90.0},  # Stop 2
        "fridge": {"x": 6.55, "y": -1.87, "theta": 180.0},  # Option A
        "cupboards": {"x": 0.6, "y": -3.55, "theta": -90.0},  # Option B
    }

    print("Setting Initial Pose to Robot Home...")
    initial_pose = create_pose(
        navigator,
        locations["robot_home"]["x"],
        locations["robot_home"]["y"],
        locations["robot_home"]["theta"],
    )
    navigator.setInitialPose(initial_pose)

    print("Waiting for Navigation to activate...")
    navigator.waitUntilNav2Active()

    print("Shrinking Safety Bubble...")
    os.system(
        "ros2 param set /local_costmap/local_costmap inflation_layer.inflation_radius 0.2"
    )
    os.system(
        "ros2 param set /global_costmap/global_costmap inflation_layer.inflation_radius 0.2"
    )
    print("Clearing Costmaps to prevent oscillation...")
    navigator.clearAllCostmaps()
    time.sleep(2)

    print("\n--- MISSION MENU ---")
    print("Where should I go first?")
    print("1: Fridge")
    print("2: Cupboards")
    choice = input("Enter choice (1 or 2): ").strip()

    if choice == "1":
        first_stop_name = "fridge"
    elif choice == "2":
        first_stop_name = "cupboards"
    else:
        print("Invalid choice. Exiting script.")
        return

    print(f">>> Leg 1: Navigating to {first_stop_name}...")
    # [FIX] Clear Costmaps before moving
    navigator.clearAllCostmaps()
    goal_1 = create_pose(
        navigator,
        locations[first_stop_name]["x"],
        locations[first_stop_name]["y"],
        locations[first_stop_name]["theta"],
    )
    navigator.goToPose(goal_1)
    while not navigator.isTaskComplete():
        pass

    print(">>> Leg 2: Navigating to Bedside Desk...")
    navigator.clearAllCostmaps()
    goal_2 = create_pose(
        navigator,
        locations["bedside_desk"]["x"],
        locations["bedside_desk"]["y"],
        locations["bedside_desk"]["theta"],
    )
    navigator.goToPose(goal_2)
    while not navigator.isTaskComplete():
        pass

    print(">>> Arrived. Waiting 2 seconds...")
    time.sleep(2)

    print(">>> Leg 3: Returning to Home Base...")
    navigator.clearAllCostmaps()
    goal_3 = create_pose(
        navigator,
        locations["robot_home"]["x"],
        locations["robot_home"]["y"],
        locations["robot_home"]["theta"],
    )
    navigator.goToPose(goal_3)
    while not navigator.isTaskComplete():
        pass

    result = navigator.getResult()
    if result == TaskResult.SUCCEEDED:
        print("Mission Complete! Robot is back home.")
    else:
        print("Mission Failed!")

    navigator.lifecycleShutdown()
    exit(0)


if __name__ == "__main__":
    main()
