# ROS 2 Jazzy Learning Sandbox

Zero-hardware ROS 2 Jazzy (Ubuntu 24.04 / WSL2) workspace built as a modular software scaffold for an upcoming ESP32-S3 + IMU wearable sensing Final Year Project.

## What's Inside (src/imu_demo)
- Pub/Sub & Signal Filtering: 100 Hz simulated IMU publisher + moving-average filter & event detector (imu_monitor).
- 3D Kinematic Modeling: Custom 2-link biomechanical leg URDF (urdf/leg.urdf) animated at 50 Hz via /joint_states.
- One-Command Launch: launch/leg_demo.launch.py with a pre-configured RViz2 layout (rviz/leg.rviz).
- Record & Replay: Verified offline playback workflow using ros2 bag (.mcap format).
<img width="1527" height="900" alt="image" src="https://github.com/user-attachments/assets/af4256d0-39b9-4922-969b-be84f8247cad" />
