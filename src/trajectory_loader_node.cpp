#include <needle_control/trajectory_loader.hpp>

int main(int argc, char** argv ){

  rclcpp::init( argc, argv );

  std::shared_ptr<trajectory_loader> loader = std::make_shared<trajectory_loader>("trajectory_loader");

  rclcpp::executors::MultiThreadedExecutor executor;
  executor.add_node(loader);
  executor.spin();


  rclcpp::shutdown();
  
  return 0;

}
