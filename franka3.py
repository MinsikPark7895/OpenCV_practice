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

#첫 번째 관절의 초기 각도
joint_to_control = 0
target_angle = 0.0

print("키보드 A/D 키로 첫 번째 관절 조작")
while p.isConnected():
    keys = p.getKeyboardEvents()

    if ord('a') in keys and keys[ord('a')] & p.KEY_IS_DOWN:
        target_angle = target_angle + 0.01

    if ord('d') in keys and keys[ord('d')] & p.KEY_IS_DOWN:
        target_angle = target_angle - 0.01

    target_angle = max(-math.pi/2, min(math.pi/2, target_angle))

    p.setJointMotorControl2(
        robot,
        jointIndex = joint_to_control,
        controlMode = p.POSITION_CONTROL,
        targetPosition = target_angle,
    )

    p.stepSimulation()
    time.sleep(1/240)
    


p.disconnect()
