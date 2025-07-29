#include <rclcpp/rclcpp.hpp>
#include <moveit_msgs/msg/cartesian_trajectory.hpp>

class trajectory_loader : public rclcpp::Node {

private:

  rclcpp::Publisher<moveit_msgs::msg::CartesianTrajectory>::SharedPtr traj_publisher;

public:

  trajectory_loader( const std::string& name );

};
