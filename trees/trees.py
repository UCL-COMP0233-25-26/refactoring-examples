"""This code produces a tree-like plot."""

INITIAL_LENGTH = 1.0
DEPTH = 5
ANGLE_DELTA = 0.4
LENGTH_SCALE = 0.6
OUTPUT_FILE = "tree.png"

from math import sin, cos
from matplotlib import pyplot as plt


def grow(branches, length):
    new_branches = []
    for x, y, angle in branches:
        left_angle = angle - ANGLE_DELTA
        lx = x + length * sin(left_angle)
        ly = y + length * cos(left_angle)

        right_angle = angle + ANGLE_DELTA
        rx = x + length * sin(right_angle)
        ry = y + length * cos(right_angle)

        plt.plot([x, lx], [y, ly])
        plt.plot([x, rx], [y, ry])

        new_branches.append((lx, ly, left_angle))
        new_branches.append((rx, ry, right_angle))

    return new_branches


def plot_tree():
    plt.plot([0, 0], [0, 1])
    branches = [(0.0, 1.0, 0.0)]
    length = INITIAL_LENGTH

    for _ in range(DEPTH):
        branches = grow(branches, length)
        length *= LENGTH_SCALE

    plt.axis("equal")
    plt.savefig(OUTPUT_FILE)


if __name__ == "__main__":
    plot_tree()
