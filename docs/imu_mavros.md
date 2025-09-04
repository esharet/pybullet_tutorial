# mavros imu

```
imu.cpp
```

- attitude: The attitude in the aeronautical frame (x-front, y-right, z-down).)
- attitude_quaternion: The attitude in the aeronautical frame (q: w, x, y, z)
- highres_imu (105): The IMU readings in SI units in NED body frame
- raw_imu (27): The RAW IMU readings for a 9DOF sensor, which is identified by the id (default IMU1). This message should always contain the true raw values without any scaling to allow data capture and system debugging.
- scaled_imu (26): The RAW IMU readings for the usual 9DOF sensor setup. 
- scaled_pressure
   

const mavlink::mavlink_message_t * msg [[maybe_unused]]

| mavlink  | mavros topic(message) |
|---|---|
| ATTITUDE (30) | **data** (sensor_msgs::msg::Imu)  |
| ATTITUDE_QUATERNION(31) |  **data** (sensor_msgs::msg::Imu)  |
| HIGHRES_IMU(105) | **data_raw** (sensor_msgs::msg::Imu)  |
| RAW_IMU(27) | **data_raw** (sensor_msgs::msg::Imu)  |
| SCALED_IMU(26) | **data_raw** (sensor_msgs::msg::Imu)  |
| SCALED_PRESSURE |   |

---

sensor_msgs/msg/Imu.msg

```
std_msgs/msg/Header header
geometry_msgs/msg/Quaternion orientation
double[9] orientation_covariance
geometry_msgs/msg/Vector3 angular_velocity
double[9] angular_velocity_covariance
geometry_msgs/msg/Vector3 linear_acceleration
double[9] linear_acceleration_covariance
```

---

**has_hr_imu** = set to true automaticlay if system send `HIGHRES_IMU` message, disabled handle/publish `RAW_IMU` and `SCALED_IMU` message.
**has_raw_imu** = set to true automaticlay if system send `RAW_IMU` message;
**has_scaled_imu** = set to true automaticlay if system send `SCALED_IMU` message, disabled handle/publish `RAW_IMU` message.
**has_att_quat** : set to true automaticlay if system send `ATTITUDE_QUATERNION` message, disabled handle/publish `ATTITUDE` message.

---

# parameters

|   |   |
|---|---|
| linear_acceleration_stdev  |   |
| angular_velocity_stdev  |   |
| orientation_stdev  |   |
| magnetic_stdev  |   |
|   |   |
