#!/bin/bash

ros2 topic pub -1  /position_controller/commands std_msgs/msg/Float64MultiArray '{ data: [0.0125, 0.055, 0.01] }'
