"""This code produces a tree-like plot using recursive branching."""

from math import sin, cos
from matplotlib import pyplot as plt
# Set up plot

# Initial branch length
branch_length = 1

# Each branch is represented as [x, y, angle]
branches=[[0,1,0]]

# Plot the trunk
plt.plot([0,0],[0,1])

# The tree depth iterations
for iteration in range(5):
    new_branches = []

    # Loop over all existing branches
    for branch_index in range(len(branches)):
        x, y, angle = branches[branch_index]

        # Left branch
        left_branch = [
            x + branch_length * sin(angle - 0.1),
            y + branch_length * cos(angle - 0.1),
            angle - 0.1
        ]

        # Right branch
        right_branch = [
            x + branch_length * sin(angle + 0.1),
            y + branch_length * cos(angle + 0.1),
            angle + 0.1
        ]

        # Store new branches
        new_branches.append(left_branch)
        new_branches.append(right_branch)

        # Draw both new branches
        plt.plot([x, left_branch[0]], [y, left_branch[1]])
        plt.plot([x, right_branch[0]], [y, right_branch[1]])

    # Update branches for next iteration
    branches = new_branches

    # Reduce branch length each generation
    branch_length = branch_length * 0.6


# Save image
plt.savefig('tree.png')
