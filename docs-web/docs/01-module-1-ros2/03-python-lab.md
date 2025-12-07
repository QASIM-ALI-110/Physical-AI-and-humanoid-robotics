# Module 1: The Robotic Nervous System (ROS 2)

## Chapter 3: Hands-on Lab: Building Your First ROS 2 Nodes in Python

This hands-on lab will guide you through the process of setting up a basic ROS 2 workspace, creating a Python package, and implementing two fundamental nodes: a publisher and a subscriber. By the end of this lab, you will have a working example of inter-node communication using ROS 2 topics.

### Prerequisites

Before you begin, ensure you have ROS 2 installed (e.g., Foxy, Galactic, Humble). This lab assumes a Linux environment (Ubuntu 20.04+) with Python 3.8+.

### Step 1: Create a ROS 2 Workspace

A workspace is a directory where you organize your ROS 2 packages.

```bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws
colcon build --symlink-install
source install/setup.bash
```

### Step 2: Create a Python Package

We'll create a new ROS 2 Python package named `my_py_pkg`.

```bash
cd ~/ros2_ws/src
ros2 pkg create --build-type ament_python my_py_pkg --dependencies rclpy
```

### Step 3: Implement the Publisher Node

Create a file named `my_py_pkg/my_py_pkg/publisher_member_function.py` with the following content:

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MinimalPublisher(Node):

    def __init__(self):
        super().__init__('minimal_publisher')
        self.publisher_ = self.create_publisher(String, 'topic', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = String()
        msg.data = 'Hello World: %d' % self.i
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing: "%s"' % msg.data)
        self.i += 1

def main(args=None):
    rclpy.init(args=args)

    minimal_publisher = MinimalPublisher()

    rclpy.spin(minimal_publisher)

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    minimal_publisher.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
```

### Step 4: Implement the Subscriber Node

Create a file named `my_py_pkg/my_py_pkg/subscriber_member_function.py` with the following content:

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MinimalSubscriber(Node):

    def __init__(self):
        super().__init__('minimal_subscriber')
        self.subscription = self.create_subscription(
            String,
            'topic',
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg):
        self.get_logger().info('I heard: "%s"' % msg.data)

def main(args=None):
    rclpy.init(args=args)

    minimal_subscriber = MinimalSubscriber()

    rclpy.spin(minimal_subscriber)

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    minimal_subscriber.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
```

### Step 5: Update `setup.py`

Modify `my_py_pkg/setup.py` to include your executables. Add the following to the `entry_points` dictionary:

```python
# ... other imports

entry_points={
    'console_scripts': [
        'talker = my_py_pkg.publisher_member_function:main',
        'listener = my_py_pkg.subscriber_member_function:main',
    ],
},
```

### Step 6: Build Your Package

Navigate back to your workspace root and build the package:

```bash
cd ~/ros2_ws
colcon build --packages-select my_py_pkg
source install/setup.bash
```

### Step 7: Run the Nodes

Open two separate terminal windows, navigate to your workspace root, source the setup file in each, and run the nodes:

**Terminal 1 (Publisher):**
```bash
source install/setup.bash
ros2 run my_py_pkg talker
```

**Terminal 2 (Subscriber):**
```bash
source install/setup.bash
ros2 run my_py_pkg listener
```

You should see the publisher sending "Hello World" messages and the subscriber receiving them. Congratulations, you've built your first ROS 2 communication system!
