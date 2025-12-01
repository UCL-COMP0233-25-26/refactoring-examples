"""
A deliberately bad implementation of 
[Boids](http://dl.acm.org/citation.cfm?doid=37401.37406)
for use as an exercise on refactoring.
This code simulates the swarming behaviour of bird-like objects ("boids").
"""

from matplotlib import pyplot as plt
from matplotlib import animation

import random

# boids_x=[random.uniform(-450,50.0) for x in range(50)]
# boids_y=[random.uniform(300.0,600.0) for x in range(50)]
# boid_x_velocities=[random.uniform(0,10.0) for x in range(50)]
# boid_y_velocities=[random.uniform(-20.0,20.0) for x in range(50)]
# boids=(boids_x,boids_y,boid_x_velocities,boid_y_velocities)

# -------------------- config constant --------------------

NUM_BOIDS = 50

X_MIN, X_MAX = -450.0, 50.0
Y_MIN, Y_MAX = 300.0, 600.0

CENTERING_FACTOR = 0.01      # fly to the center
AVOID_RADIUS_SQ = 100        # too close - distance^2
MATCH_RADIUS_SQ = 10000      # match velocity's neighbor^2
MATCH_FACTOR = 0.125         # match velocity strength

# -------------------- initialize --------------------

def create_boids(num_boids: int = NUM_BOIDS):
    """Create a group of boids and return four lists: (xs, ys, xvs, yvs)."""
    boid_x_positions = [random.uniform(X_MIN, X_MAX) for _ in range(num_boids)]
    boid_y_positions = [random.uniform(Y_MIN, Y_MAX) for _ in range(num_boids)]
    boid_x_velocities = [random.uniform(0.0, 10.0) for _ in range(num_boids)]
    boid_y_velocities = [random.uniform(-20.0, 20.0) for _ in range(num_boids)]
    return boid_x_positions, boid_y_positions, boid_x_velocities, boid_y_velocities


# -------------------- The smaller functions resulting from the rule division --------------------


def fly_towards_center(xs, ys, xvs, yvs, factor=CENTERING_FACTOR):
    """Rule 1: Move towards the center of the group (cohesion)）"""
    num_boids = len(xs)
    for i in range(num_boids):
        for j in range(num_boids):
            xvs[i] += (xs[j] - xs[i]) * factor / num_boids
            yvs[i] += (ys[j] - ys[i]) * factor / num_boids


def avoid_close_boids(xs, ys, xvs, yvs, min_distance_sq=AVOID_RADIUS_SQ):
    """Rule 2: Keep a distance from overly close neighbors."""
    num_boids = len(xs)
    for i in range(num_boids):
        for j in range(num_boids):
            dx = xs[j] - xs[i]
            dy = ys[j] - ys[i]
            distance_sq = dx * dx + dy * dy
            if distance_sq < min_distance_sq:
                # Use "I - Other" instead of "Other - I", which makes the logic clearer.
                xvs[i] += -dx
                yvs[i] += -dy


def match_velocity(xs, ys, xvs, yvs,
                   neighbour_distance_sq=MATCH_RADIUS_SQ,
                   factor=MATCH_FACTOR):
    """Rule 3: Maintain a speed that is approximately the same as that of nearby boids (alignment）"""
    num_boids = len(xs)
    for i in range(num_boids):
        for j in range(num_boids):
            dx = xs[j] - xs[i]
            dy = ys[j] - ys[i]
            distance_sq = dx * dx + dy * dy
            if distance_sq < neighbour_distance_sq:
                xvs[i] += (xvs[j] - xvs[i]) * factor / num_boids
                yvs[i] += (yvs[j] - yvs[i]) * factor / num_boids


def move_boids(xs, ys, xvs, yvs):
    """updat velocity according to position"""
    for i in range(len(xs)):
        xs[i] += xvs[i]
        ys[i] += yvs[i]





# def update_boids(boids):
#     xs,ys,xvs,yvs=boids
#     # Fly towards the middle
#     for i in range(len(xs)):
#         for j in range(len(xs)):
#             xvs[i]=xvs[i]+(xs[j]-xs[i])*0.01/len(xs)
#     for i in range(len(xs)):
#         for j in range(len(xs)):
#             yvs[i]=yvs[i]+(ys[j]-ys[i])*0.01/len(xs)
#     # Fly away from nearby boids
#     for i in range(len(xs)):
#         for j in range(len(xs)):
#             if (xs[j]-xs[i])**2 + (ys[j]-ys[i])**2 < 100:
#                 xvs[i]=xvs[i]+(xs[i]-xs[j])
#                 yvs[i]=yvs[i]+(ys[i]-ys[j])
#     # Try to match speed with nearby boids
#     for i in range(len(xs)):
#         for j in range(len(xs)):
#             if (xs[j]-xs[i])**2 + (ys[j]-ys[i])**2 < 10000:
#                 xvs[i]=xvs[i]+(xvs[j]-xvs[i])*0.125/len(xs)
#                 yvs[i]=yvs[i]+(yvs[j]-yvs[i])*0.125/len(xs)
#     # Move according to velocities
#     for i in range(len(xs)):
#         xs[i]=xs[i]+xvs[i]
#         ys[i]=ys[i]+yvs[i]


# -------------------- high level interface --------------------


def update_boids(boids):
    """Perform a further update for the entire group of boids."""
    xs, ys, xvs, yvs = boids

    fly_towards_center(xs, ys, xvs, yvs)
    avoid_close_boids(xs, ys, xvs, yvs)
    match_velocity(xs, ys, xvs, yvs)
    move_boids(xs, ys, xvs, yvs)



if __name__ == "__main__":
    boids = create_boids()

    figure = plt.figure()
    axes = plt.axes(xlim=(X_MIN, X_MAX), ylim=(Y_MIN, Y_MAX))
    scatter = axes.scatter(boids[0], boids[1])

    def animate(frame):
        update_boids(boids)
        scatter.set_offsets(list(zip(boids[0], boids[1])))
        return scatter,

    anim = animation.FuncAnimation(
        figure, animate, frames=50, interval=50
    )
    plt.show()
