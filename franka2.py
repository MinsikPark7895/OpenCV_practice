import time
import pybullet as p
import pybullet_data as pd
import math

physics = p.connect(p.GUI)
p.setAdditionalSearchPath(pd.getDataPath())#*.urdf, *.obj
p.resetSimulation()

p.setGravity(0, 0, -9.81)
p.setRealTimeSimulation(0)
p.setTimeStep(1/240)

plane = p.loadURDF("plane.urdf")
robot = p.loadURDF("franka_panda/panda.urdf", [0, 0, 0], useFixedBase=True)

movable = []
finger = []

for i in range(p.getNumJoints(robot)):
    j = p.getJointInfo(robot, i)
    name = j[1].decode()
    jtype = j[2]
    if jtype in (p.JOINT_REVOLUTE, p.JOINT_PRISMATIC):
        if "finger" in name:
            finger.append(i)
        else:
            movable.append(i)

arm = movable

home = [0, -0.5, 0, -2.0, 0, 1.5, 0.8]
p.setJointMotorControlArray(
    robot,
    arm[:7],
    p.POSITION_CONTROL,
    targetPositions = home,
    positionGains = [0.04]*7
    )

for _ in range(1000):
    p.stepSimulation()
    time.sleep(1/240)
    
def set_gripper(opening = 0.04):
    p.setJointMotorControlArray(
        robot,
        finger,
        controlMode = p.POSITION_CONTROL,
        targetPositions = [opening, opening],
        forces = [20, 20]
        )

set_gripper(0.04)
for _ in range(400):
    p.stepSimulation()
    time.sleep(1/240)

set_gripper(0.0)
for _ in range(400):
    p.stepSimulation()
    time.sleep(1/240) #400/240

print("시뮬레이션 창이 유지 됩니다.")
while p.isConnected():
    p.stepSimulation()
    time.sleep(1/240)

p.disconnect()
 
