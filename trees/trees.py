from math import sin, cos
from matplotlib import pyplot as plt

# Configuration
branch_length = 1
# List of current branch tips: [x, y, angle]
tips = [[0, 1, 0]]

# Draw the trunk
plt.plot([0, 0], [0, 1])

# Generate branches
for generation in range(5):
    new_tips = []
    
    for tip in tips:
        x, y, angle = tip  # Unpack for clarity
        
        # Calculate left branch
        angle_left = angle - 0.1
        x_left = x + branch_length * sin(angle_left)
        y_left = y + branch_length * cos(angle_left)
        
        # Calculate right branch
        angle_right = angle + 0.1
        x_right = x + branch_length * sin(angle_right)
        y_right = y + branch_length * cos(angle_right)
        
        # Store new tips
        new_tips.append([x_left, y_left, angle_left])
        new_tips.append([x_right, y_right, angle_right])
        
        # Draw the branches
        plt.plot([x, x_left], [y, y_left])
        plt.plot([x, x_right], [y, y_right])
    
    # Update for next generation
    tips = new_tips
    branch_length *= 0.6

plt.savefig('tree.png')