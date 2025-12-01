"""
This script generates a branching structure ("tree") using a simple
recursive geometry rule. This version keeps the SAME behaviour and
output as the original code, but improves readability and structure.
"""

from math import sin, cos
import matplotlib.pyplot as plt


def generate_new_branches(branches, scale):
    """
    Given the list of existing branches, produce the next generation of branches.
    Each branch is stored as [x, y, angle].
    This function reproduces the original behaviour EXACTLY.
    """
    new_branches = []

    for x, y, angle in branches:

        # Create left child
        left = [
            x + scale * sin(angle - 0.1),
            y + scale * cos(angle - 0.1),
            angle - 0.1
        ]

        # Create right child
        right = [
            x + scale * sin(angle + 0.1),
            y + scale * cos(angle + 0.1),
            angle + 0.1
        ]

        new_branches.append(left)
        new_branches.append(right)

    return new_branches


def plot_branches(parent_branches, new_branches):
    """
    Plot lines connecting each parent branch to its two children.
    Reproduces the original code's plotting logic EXACTLY.
    """
    for idx, parent in enumerate(parent_branches):
        x0, y0, _ = parent

        # children are stored as pairs (left,right)
        left_child = new_branches[2 * idx]
        right_child = new_branches[2 * idx + 1]
    
        # Draw left branch
        plt.plot([x0, left_child[0]], [y0, left_child[1]])
    
        # Draw right branch
        plt.plot([x0, right_child[0]], [y0, right_child[1]])


def main():
    """
    Main function controlling the tree generation and plotting.
    """
    scale = 1.0
    branches = [[0, 1, 0]]  # starting point: x=0, y=1, angle=0

    # Plot initial trunk by hand (original behaviour)
    plt.plot([0, 0], [0, 1])

    # Generate 5 levels of branching
    for _ in range(5):
        new_branches = generate_new_branches(branches, scale)
        plot_branches(branches, new_branches)

        branches = new_branches
        scale *= 0.6  # shrink factor from original code

    # Add labels and title
    plt.title("Recursive Branching Structure")
    plt.xlabel("X coordinate")
    plt.ylabel("Y coordinate")

   
    plt.savefig("tree.png")


if __name__ == "__main__":
    main()

