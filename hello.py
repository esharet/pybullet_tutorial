import pybullet as p
import pybullet_data
import numpy as np
import cv2
import time

# Initialize PyBullet
p.connect(p.GUI)  # or p.DIRECT for non-GUI
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

# Load terrain (optional, replace with your heightmap.png)
terrain = p.loadURDF("plane.urdf")  # Default flat plane
# For real terrain:
# terrain_data = cv2.imread("/path/to/terrain_heightmap.png", cv2.IMREAD_GRAYSCALE)
# heightfield = terrain_data.flatten().astype(np.float32) / 255.0 * 50.0  # Max height 50m
# terrain = p.createCollisionShape(p.GEOM_HEIGHTFIELD, heightfieldData=heightfield,
#                                  numHeightfieldRows=terrain_data.shape[0],
#                                  numHeightfieldColumns=terrain_data.shape[1],
#                                  heightfieldTextureScaling=1000.0 / terrain_data.shape[0])
# p.createMultiBody(0, terrain)

# Camera parameters
camera_pos = [0, 0, 10]  # Start at x=0, y=0, z=10m
velocity = 5.0  # 5 m/s in x-direction
width, height = 640, 480
fov, aspect, near, far = 60, width/height, 0.1, 100.0
projection_matrix = p.computeProjectionMatrixFOV(fov, aspect, near, far)

# Video writer
video_writer = cv2.VideoWriter('output.mp4', cv2.VideoWriter_fourcc(*'mp4v'), 30.0, (width, height))

# Simulation loop
start_time = time.time()
while time.time() - start_time < 10:  # Record for 10 seconds
    # Update camera position (5 m/s in x-direction)
    camera_pos[0] += velocity * (1.0 / 30.0)  # Assuming 30 FPS
    target_pos = [camera_pos[0], camera_pos[1], 0]  # Look downward
    view_matrix = p.computeViewMatrix(camera_pos, target_pos, [0, 1, 0])  # Up vector: y-axis

    # Render camera image
    _, _, rgb, _, _ = p.getCameraImage(width, height, view_matrix, projection_matrix,
                                    renderer=p.ER_BULLET_HARDWARE_OPENGL)
    rgb = np.reshape(rgb, (height, width, 4))[:, :, :3]  # Remove alpha channel
    rgb = cv2.cvtColor(rgb, cv2.COLOR_RGBA2BGR)

    # Write to video
    video_writer.write(rgb)
    cv2.imshow('Camera Feed', rgb)
    cv2.waitKey(1)

    # Step simulation
    p.stepSimulation()
    time.sleep(1.0 / 30.0)  # Simulate at 30 FPS

# Cleanup
video_writer.release()
cv2.destroyAllWindows()
p.disconnect()
