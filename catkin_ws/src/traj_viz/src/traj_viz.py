#!/usr/bin/env python3
import rospy, math, time
from nav_msgs.msg import Odometry, Path
from geometry_msgs.msg import PoseStamped
from visualization_msgs.msg import Marker
from std_srvs.srv import Empty, EmptyResponse

class TrajViz:
    def __init__(self):
        # params
        self.frame = rospy.get_param("~frame", "odom")
        self.odom_topic = rospy.get_param("~odom_topic", "/odom")
        self.path_topic = rospy.get_param("~path_topic", "/nav_msgs/Path")
        self.stripe_topic = rospy.get_param("~marker_topic", "/visualization_msgs/Marker")
        self.min_dist = rospy.get_param("~min_dist", 0.02)    # record every ~2cm
        self.min_dt   = rospy.get_param("~min_dt", 0.05)      # or at least every 50ms
        self.max_pts  = rospy.get_param("~max_points", 5000)

        # publishers
        self.path_pub = rospy.Publisher(self.path_topic, Path, queue_size=1, latch=True)
        self.mark_pub = rospy.Publisher(self.stripe_topic, Marker, queue_size=1, latch=True)

        # state
        self.path = Path(); self.path.header.frame_id = self.frame
        self.last_xy = None; self.last_t = 0.0

        # clear service
        rospy.Service("~clear", Empty, self.clear_srv)

        rospy.Subscriber(self.odom_topic, Odometry, self.odom_cb)

    def clear_srv(self, _):
        self.path.poses = []
        self.last_xy = None
        self.publish_all(rospy.Time.now())
        return EmptyResponse()

    def odom_cb(self, odom):
        ps = PoseStamped()
        ps.header = odom.header
        if not ps.header.frame_id:
            ps.header.frame_id = self.frame
        ps.pose = odom.pose.pose

        x, y = ps.pose.position.x, ps.pose.position.y
        t = ps.header.stamp.to_sec() if ps.header.stamp else time.time()

        accept = (self.last_xy is None) \
                 or (math.hypot(x - self.last_xy[0], y - self.last_xy[1]) >= self.min_dist) \
                 or (t - self.last_t >= self.min_dt)

        if accept:
            self.path.header.stamp = ps.header.stamp
            self.path.header.frame_id = ps.header.frame_id
            self.path.poses.append(ps)
            if len(self.path.poses) > self.max_pts:
                self.path.poses = self.path.poses[::2]  # downsample
            self.last_xy = (x, y); self.last_t = t
            self.publish_all(ps.header.stamp)

    def publish_all(self, stamp):
        # Path
        self.path.header.stamp = stamp
        self.path_pub.publish(self.path)

        # Marker (LINE_STRIP)
        m = Marker()
        m.header.stamp = stamp
        m.header.frame_id = self.path.header.frame_id
        m.ns = "trajectory"; m.id = 0
        m.type = Marker.LINE_STRIP
        m.action = Marker.ADD
        m.scale.x = 0.03          # line width (m)
        m.color.r, m.color.g, m.color.b, m.color.a = 1.0, 0.1, 0.6, 1.0  # purple-ish
        m.pose.orientation.w = 1.0
        m.points = [p.pose.position for p in self.path.poses]
        self.mark_pub.publish(m)

if __name__ == "__main__":
    rospy.init_node("traj_viz")
    TrajViz()
    rospy.spin()
