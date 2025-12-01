"""
A deliberately bad implementation of 
[Boids](http://dl.acm.org/citation.cfm?doid=37401.37406)
for use as an exercise on refactoring.
This code simulates the swarming behaviour of bird-like objects ("boids").
"""

from matplotlib import pyplot as plt
from matplotlib import animation

import random

boids_x=[random.uniform(-450,50.0) for x in range(50)]
boids_y=[random.uniform(300.0,600.0) for x in range(50)]
boid_x_velocities=[random.uniform(0,10.0) for x in range(50)]
boid_y_velocities=[random.uniform(-20.0,20.0) for x in range(50)]
boids=(boids_x,boids_y,boid_x_velocities,boid_y_velocities)

def update_boids(boids):
    xs,ys,xvs,yvs=boids
    # Fly towards the middle
    for xi, xvi in zip(xs,xvs):
        for xj in xs:
            xvi =xvi+(xj-xi*0.01/len(xs))
    for yi,yvi in zip(ys,yvs):
        for yj in ys:
            yvi=yvi+(yj-yi)*0.01/len(xs)
    # Fly away from nearby boids
    for xi, yi, yvi, xvi in zip(xs,ys,yvs,xvs):
        for xj,yj,xvj, yvj in zip(xs,ys,xvs,yvs):
            if (xj-xi)**2 + (yj-yi)**2 < 100:
                xvi=xvi+(xi-xj)
                yvi=yvi+(yi-yj)
    # Try to match speed with nearby boids
    for xi, yi, xvi, yvi in zip(xs,ys,xvs,yvs):
        for xj, yj, xvj,yvj in zip(xs,ys,xvs,yvs):
            if (xi-xj)**2 + (yj-yi)**2 < 10000:
                xvi =xvi+(xvj-xvi)*0.125/len(xs)
                yvi =yvi+(yvj-yvi)*0.125/len(xs)
    # Move according to velocities
    for i in xs:
        xs[i]=xs[i]+xvs[i]
        ys[i]=ys[i]+yvs[i]
