"""Generate and save a simple tree-like fractal plot."""

from math import sin, cos
from typing import List, Tuple

from matplotlib import pyplot as plt

# A branch is represented as (x, y, angle)
Branch = Tuple[float, float, float]


def grow_tree(
    depth: int = 5,
    initial_length: float = 1.0,
    angle_delta: float = 0.1,
    length_scale: float = 0.6,
    output_file: str = "tree.png",
) -> None:
    """Draw a tree-like fractal and save it as an image.

    Parameters
    ----------
    depth:
        How many branching levels the tree has.
    initial_length:
        Length of the first branches (after the trunk).
    angle_delta:
        Angle difference (in radians) between the two child branches.
    length_scale:
        Factor by which the branch length shrinks at each level.
    output_file:
        Path of the image file to save.
    """
    # Start with a single branch at the top of the trunk: (x, y, angle)
    branches: List[Branch] = [(0.0, 1.0, 0.0)]

    fig, ax = plt.subplots()

    # Draw the trunk from (0, 0) to (0, 1)
    ax.plot([0, 0], [0, 1])

    length = initial_length
    for _ in range(depth):
        new_branches: List[Branch] = []

        for x, y, angle in branches:
            # Left child
            left_angle = angle - angle_delta
            left_x = x + length * sin(left_angle)
            left_y = y + length * cos(left_angle)
            left_branch: Branch = (left_x, left_y, left_angle)

            # Right child
            right_angle = angle + angle_delta
            right_x = x + length * sin(right_angle)
            right_y = y + length * cos(right_angle)
            right_branch: Branch = (right_x, right_y, right_angle)

            # Save children and draw the two new segments
            new_branches.extend((left_branch, right_branch))
            ax.plot([x, left_x], [y, left_y])
            ax.plot([x, right_x], [y, right_y])

        branches = new_branches
        length *= length_scale

    ax.set_aspect("equal")
    ax.axis("off")

    fig.savefig(output_file, bbox_inches="tight")


if __name__ == "__main__":
    grow_tree()
