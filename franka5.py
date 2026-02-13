import time
import pybullet as p
import pybullet_data as pd
import math
from ultralytics import YOLO
import numpy as np

physics = p.connect(p.GUI)
p.setAdditionalSearchPath(pd.getDataPath())#*.urdf, *.obj
p.resetSimulation()

p.setGravity(0, 0, -9.81)
p.setRealTimeSimulation(0)
p.setTimeStep(1/240)

plane = p.loadURDF("plane.urdf")
robot = p.loadURDF("franka_panda/panda.urdf", [0, 0, 0], useFixedBase=True)

# 객체 로드 
duck_position = [0.5, 0.5, 0.0]
duck = p.loadURDF("duck_vhacd.urdf", duck_position)

# 로봇 팔의 관절 정보
num_joints = p.getNumJoints(robot)
movable_joints = [i for i in range(num_joints) if p.getJointInfo(robot, i)[2] in [p.JOINT_REVOLUTE, p.JOINT_PRISMATIC]]
end_effector_link_index = 8

# GUI 화면 시점 조정
p.resetDebugVisualizerCamera(
    cameraDistance=1.5,
    cameraYaw=50,
    cameraPitch=35,
    cameraTargetPosition=[0, 0, 0.5]
)

# YOLO 로드
yolo_model = YOLO('yolov8n.pt')

# 카메라 설정
width, height = 640, 480
proj_matrix = p.computeProjectionMatrixFOV(
    fov = 60,
    aspect = width/height,
    nearVal = 0.1,
    farVal = 100.0
)

target_robot_pos = duck_position

while p.isConnected():
    link_state = p.getLinkState(robot, end_effector_link_index)
    link_pos = link_state[0]
    link_orn = link_state[1]

    view_matrix = p.computeViewMatrixFromYawPitchRoll(
        cameraTargetPosition = link_pos,
        distance = 0.1,
        yaw = 90,
        pitch = 0,
        roll = 0,
        upAxisIndex = 2
    )

    # YOLO 이미지 캡쳐
    img_arr = p.getCameraImage(width, height, view_matrix, proj_matrix)
    img_rgb = np.reshape(img_arr[2], (height, width, 4))[:,:,:3]

    results = yolo_model.predict(source = img_rgb, save=False, verbose=False)

    joint_pose = p.calculateInverseKinematics(
        bodyUniqueId = robot,
        endEffectorLinkIndex=end_effector_link_index,
        targetPosition = target_robot_pos
    )

    p.setJointMotorControlArray(
        robot,
        jointIndices = movable_joints,
        controlMode = p.POSITION_CONTROL,
        targetPositions = joint_pose,
    )

    p.stepSimulation()
    time.sleep(1/240)

p.disconnect()

    
