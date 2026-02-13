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

# 초기 카메라 시점 설정
p.resetDebugVisualizerCamera(cameraDistance=1.5, cameraYaw=50, cameraPitch=35, cameraTargetPosition=[0, 0, 0.5])

arm_joints = []
for i in range(p.getNumJoints(robot)):
    j = p.getJointInfo(robot, i)
    jtype = j[2]
    if jtype in (p.JOINT_REVOLUTE, p.JOINT_PRISMATIC):
        if "finger" not in j[1].decode():
            arm_joints.append(i)

# 각 관절의 초기 목표 각도 설정
target_angle = [0.0]*len(arm_joints)

while p.isConnected():
    keys = p.getKeyboardEvents()

    if ord('a') in keys and keys[ord('a')] & p.KEY_IS_DOWN:
        target_angle[0] += 0.01

    if ord('d') in keys and keys[ord('d')] & p.KEY_IS_DOWN:
        target_angle[0] -= 0.01

    if ord('z') in keys and keys[ord('z')] & p.KEY_IS_DOWN:
        target_angle[1] += 0.01

    if ord('c') in keys and keys[ord('c')] & p.KEY_IS_DOWN:
        target_angle[1] -= 0.01

    if ord('e') in keys and keys[ord('e')] & p.KEY_IS_DOWN:
        target_angle[2] += 0.01

    if ord('r') in keys and keys[ord('r')] & p.KEY_IS_DOWN:
        target_angle[2] -= 0.01

    p.setJointMotorControlArray(
        robot,
        jointIndices = arm_joints,
        controlMode = p.POSITION_CONTROL,
        targetPositions = target_angle,
        positionGains = [0.04] * len(arm_joints)
    )

    p.stepSimulation()
    time.sleep(1/240)

p.disconnect()
