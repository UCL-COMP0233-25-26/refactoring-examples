"""This code produces a tree-like plot."""

from math import sin, cos
from matplotlib import pyplot as plt

NUM_ITERATIONS = 5
ANGLE_DEVIATION = 0.1
branch_length = 1.0
START_X, START_Y = 0.0, 0.0
current_ends = [[0.0, 1.0, 0.0]]

# Draw the main trunk of the tree
plt.plot([START_X, current_ends[0][0]], [START_Y, current_ends[0][1]], color='brown')

# Iteratively generate branches
for i in range(NUM_ITERATIONS):
    next_ends = []
    
    # Loop through all branch endpoints in the current_ends
    for j in range(len(current_ends)):
        start_x, start_y, current_angle = current_ends[j]
        angle_left = current_angle - ANGLE_DEVIATION
        # The x-coordinate of the end point of the new branch
        end_x_left = start_x + branch_length * math.sin(angle_left)
        # The Y-coordinate of the end point of the new branch
        end_y_left = start_y + branch_length * math.cos(angle_left)
        
        next_ends.append([end_x_left, end_y_left, angle_left])
        
        # The Angle of the new branch
        angle_right = current_angle + ANGLE_DEVIATION
        # The x-coordinate of the end point of the new branch
        end_x_right = start_x + branch_length * math.sin(angle_right)
        # The y-coordinate of the end point of the new branch
        end_y_right = start_y + branch_length * math.cos(angle_right)
        
        next_ends.append([end_x_right, end_y_right, angle_right])
        
        
        # Draw the two newly generated branches
        plt.plot([start_x, end_x_left], [start_y, end_y_left], color='green', linewidth=0.8)
        plt.plot([start_x, end_x_right], [start_y, end_y_right], color='green', linewidth=0.8)
        
        
    current_ends = next_ends
    branch_length *= 0.6


plt.axis('equal') 
plt.axis('off')
plt.savefig('fractal_tree.png')
plt.show()