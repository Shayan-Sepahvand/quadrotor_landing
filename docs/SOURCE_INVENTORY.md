# Source inventory

The supplied ZIP contains six Python scripts, a root MIT license, a Git ignore file and Git metadata. No source files have been renamed or modified. Git internals are omitted from the enhanced distribution; the original repository's history should remain in its existing checkout.

| File | Purpose observed during static inspection |
|---|---|
| `src/fuzz.py` | Fuzzy-system class and membership/rule definitions |
| `src/landing.py` | Image mask and point-set selection helper class |
| `src/rgbImageSubscriber.py` | Main ROS perception research prototype |
| `src/lib_cloud_conversion_between_Open3D_and_ROS.py` | Point-cloud format conversion helper and embedded example |
| `src/world_to_camera_optical.py` | ROS transform-related pose helper |
| `src/visulization/simulationFigures.py` | Offline plotting of stored NumPy arrays |

## Dependency inventory (not a validated installation specification)

Observed third-party Python imports: NumPy, OpenCV (`cv2`), Open3D, SciPy, Matplotlib, `UPAFuzzySystems`, and `ros_numpy`.

ROS-related imports include `rospy`, `tf`, `cv_bridge`, `sensor_msgs`, `geometry_msgs`, and `std_msgs`. The publication also reports ROS/Gazebo and ORB-SLAM3. Package versions and a matching workspace snapshot are not available in the upload. The paper reports Python 3.8.10 and C++14; the supplied archive has Python scripts only.

The missing `rev_index` and `bestORBFinder` imports are project-local names or externally supplied modules whose provenance has not been established. `UPAFuzzySystems` is imported but not bundled. No package manifest, build configuration, simulator worlds, test point clouds, NumPy datasets or archived result logs were supplied.

The `visulization` directory spelling remains unchanged to avoid breaking any external references. The source-integrity manifest is in `checks/source_sha256.json`.
