cmake_minimum_required(VERSION 3.8)
project(needle_control)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)
find_package(zaber_robot_driver REQUIRED)
find_package(aurora_description REQUIRED)
find_package(broyden_needle_controller REQUIRED)
find_package(spacenav_teleop_needle_controller REQUIRED)
find_package(rclcpp)
find_package(moveit_msgs)

include_directories( include )

add_library( trajectory_loader src/trajectory_loader.cpp)
ament_target_dependencies( trajectory_loader rclcpp moveit_msgs )

add_executable( trajectory_loader_node src/trajectory_loader_node.cpp )
target_link_libraries( trajectory_loader_node trajectory_loader )

install(
  DIRECTORY launch config urdf 
  DESTINATION share/${PROJECT_NAME}
  )
install(
  TARGETS trajectory_loader
  LIBRARY
  DESTINATION lib
  )
install(
  TARGETS trajectory_loader_node
  DESTINATION lib/${PROJECT_NAME}
  )
install(
  FILES scripts/move_entry.sh scripts/mode_switch.sh
  PERMISSIONS OWNER_EXECUTE GROUP_EXECUTE OWNER_READ GROUP_READ
  DESTINATION lib/${PROJECT_NAME}
  )

ament_package()
