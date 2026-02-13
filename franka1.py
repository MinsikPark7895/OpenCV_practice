import time
import pybullet as p
import pybullet_data as pd

physics = p.connect(p.GUI)
p.setAdditionalSearchPath(pd.getDataPath()) #*.urdf, *.obj
p.resetSimulation()

p.setGravity(0, 0, -9.8)
p.setRealTimeSimulation(0)

plane = p.loadURDF("plane.urdf")
robot = p.loadURDF("franka_panda/panda.urdf", [0, 0, 0], useFixedBase=True)

#관절 정보
num_joints = p.getNumJoints(robot)
print(num_joints)

for i in range(num_joints):
    info = p.getJointInfo(robot, i) # 관절의 인덱스, 이름, 타입, ...
    joint_index = info[0]
    joint_name = info[1].decode()
    joint_type = info[2]  # 0: revolute, 1: prismatic, 4: fixed
    link_name = info[12].decode()
    print(f"{joint_index}, {joint_name}, {joint_type}, {link_name}")

p.disconnect()
