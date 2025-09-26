#!/usr/bin/env python3
import rospy, math
from geometry_msgs.msg import Twist

def main():
    rospy.init_node("circle_cmd")
    topic   = rospy.get_param("~cmd_vel_topic", "/cmd_vel")
    rate_hz = rospy.get_param("~rate", 30)

    mode = rospy.get_param("~mode", "diff")  # "diff" or "holonomic"
    duration = rospy.get_param("~duration", 0.0)  # seconds; 0 = forever

    # For "diff": v forward (m/s) and w yaw (rad/s).  Circle radius R = v/w
    v = rospy.get_param("~v", 0.3)      # m/s
    w = rospy.get_param("~w", 0.3)      # rad/s  (R ≈ 1.0 m if v=0.3, w=0.3)

    # For "holonomic": linear speed around circle and radius
    speed = rospy.get_param("~speed", 0.4)  # tangential speed (m/s)
    radius = rospy.get_param("~radius", 1.0)

    pub = rospy.Publisher(topic, Twist, queue_size=1)
    r = rospy.Rate(rate_hz)
    t0 = rospy.Time.now().to_sec()

    try:
        while not rospy.is_shutdown():
            t = rospy.Time.now().to_sec() - t0
            if duration > 0.0 and t > duration:
                break

            msg = Twist()

            if mode == "holonomic":
                # keep heading roughly constant; move in circle in the XY plane
                # angular frequency omega_c = speed / radius
                if radius <= 0.0:
                    omega_c = 0.0
                else:
                    omega_c = speed / radius
                msg.linear.x =  speed * math.cos(omega_c * t)
                msg.linear.y =  speed * math.sin(omega_c * t)
                msg.angular.z = 0.0
            else:
                # "diff": forward + yaw → circle of R=v/w (w!=0)
                msg.linear.x  = v
                msg.angular.z = w

            pub.publish(msg)
            r.sleep()
    finally:
        # stop safely
        pub.publish(Twist())

if __name__ == "__main__":
    main()
