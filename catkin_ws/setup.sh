#!/usr/bin/env bash

sudo apt-get install ros-noetic-realsense2-description ros-noetic-realsense2-camera
sudo apt-get install ros-noetic-gazebo-ros-pkgs ros-noetic-image-view
sudo apt-get install ros-noetic-rqt-image-view
sudo apt-get install ros-noetic-image-transport-plugins
sudo apt-get install ros-noetic-teleop-twist-keyboard
sudo apt-get install ros-noetic-gazebo-ros-pkgs ros-noetic-gazebo-ros-control
sudo apt-get install ros-noetic-velodyne-description ros-noetic-velodyne-simulator
sudo apt-get install ros-noetic-gazebo-plugins
sudo apt-get install ros-noetic-gazebo-msgs
sudo apt-get install ros-noetic-rqt-graph
source devel/setup.bash
catkin_make



