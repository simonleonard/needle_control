#include <needle_control/trajectory_loader.hpp>
#include <fstream>

trajectory_loader::trajectory_loader( const std::string& name ) : Node( name ){

  traj_publisher = create_publisher<moveit_msgs::msg::CartesianTrajectory>("/trajectory", 10);

  declare_parameter( "reference_frame", rclcpp::ParameterType::PARAMETER_STRING );
  declare_parameter( "tracked_frame", rclcpp::ParameterType::PARAMETER_STRING );
  declare_parameter( "period", rclcpp::ParameterType::PARAMETER_INTEGER );
  declare_parameter( "csv_file", rclcpp::ParameterType::PARAMETER_STRING );
  
  int period=0;
  if( !get_parameter( "period", period ) ){
    RCLCPP_ERROR( get_logger(), "Parameter period is not set.");
  }
  
  std::string file;
  if( !get_parameter( "csv_file", file ) ){
    RCLCPP_ERROR( get_logger(), "Parameter csv_file is not set.");
  }

  std::string reference_frame;
  if( !get_parameter( "reference_frame", reference_frame ) ){
    RCLCPP_ERROR( get_logger(), "Parameter reference_frame is not set.");
  }

  std::string tracked_frame;
  if( !get_parameter( "tracked_frame", tracked_frame ) ){
    RCLCPP_ERROR( get_logger(), "Parameter tracked_frame is not set.");
  }
  
  if( 0 < period && !file.empty() && !reference_frame.empty() && !tracked_frame.empty() ){
    
    std::ifstream ifs;
    ifs.open( file.c_str() );

    int pointcnt=0, linecnt=0; 
    bool error = false;

    moveit_msgs::msg::CartesianTrajectory trajectory;
    std::chrono::milliseconds duration(0);
    
    while( ifs.good() ){
      
      char line[256];
      ifs.getline( line, 256 );
      if( ifs.good() ){

	double x, y, z;
	int dt;
	int n = sscanf( line, "%lf %lf %lf %d", &x, &y, &z, &dt );

	switch(n){

	case EOF:
	  RCLCPP_WARN_STREAM( get_logger(), "Skipping empty line " << ++linecnt << "." );
	  break;
	  
	case 3:
	  {
	    moveit_msgs::msg::CartesianTrajectoryPoint p;
	    RCLCPP_INFO_STREAM( get_logger(), " "
				<< ++pointcnt
				<< std::setw(15) << x 
				<< std::setw(15) << y 
				<< std::setw(15) << z
				);
	    linecnt++;
	    p.point.pose.position.x = x;
	    p.point.pose.position.y = y;
	    p.point.pose.position.z = z;
	    p.point.pose.orientation.x = 0.0;
	    p.point.pose.orientation.y = 0.0;
	    p.point.pose.orientation.z = 0.0;
	    p.point.pose.orientation.w = 1.0;
	    duration = duration + std::chrono::milliseconds(period);
	    p.time_from_start = rclcpp::Duration( duration );
	    trajectory.points.push_back( p );
	  }
	  break;
	  
	case 4:
	  {
	    moveit_msgs::msg::CartesianTrajectoryPoint p;
	    RCLCPP_INFO_STREAM( get_logger(), " "
				<< ++pointcnt
				<< std::setw(15) << x 
				<< std::setw(15) << y 
				<< std::setw(15) << z
				<< std::setw(15) << dt
				);
	    linecnt++;
	    p.point.pose.position.x = x;
	    p.point.pose.position.y = y;
	    p.point.pose.position.z = z;
	    p.point.pose.orientation.x = 0.0;
	    p.point.pose.orientation.y = 0.0;
	    p.point.pose.orientation.z = 0.0;  
	    p.point.pose.orientation.w = 1.0;
	    duration = duration + std::chrono::milliseconds(period);
	    p.time_from_start = rclcpp::Duration( duration );
	    trajectory.points.push_back( p );
	  }
	  break;
	  
	default:
	  RCLCPP_ERROR_STREAM( get_logger(), "Check line " << linecnt << ". Read: " << line );
	  error = true;
	  break;
	  
	}
      }
      
    }    
    ifs.close();

    if( error ){
      RCLCPP_ERROR( get_logger(), "Trajectory not loaded. Check errors" );
    }
    else{
      RCLCPP_INFO_STREAM( get_logger(), "Loaded " << pointcnt << " trajectory points.");
      trajectory.header.stamp = now();
      trajectory.header.frame_id = reference_frame;
      trajectory.tracked_frame = tracked_frame;
      traj_publisher->publish( trajectory );
    }
  }
  else{
    RCLCPP_ERROR( get_logger(), "Trajecory not loaded." );
  }
  
}
