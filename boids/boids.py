"""
A deliberately bad implementation of 
[Boids](http://dl.acm.org/citation.cfm?doid=37401.37406)
for use as an exercise on refactoring.
This code simulates the swarming behaviour of bird-like objects ("boids").
"""

from matplotlib import pyplot as plt
from matplotlib import animation

import random

boids_xy=[random.uniform(-450,50.0) for x in range(50), random.uniform(300.0,600.0) for x in range(50)]
boid_xy_velocities=[random.uniform(0,10.0) for x in range(50), random.uniform(-20.0,20.0) for x in range(50)]
boids=(boids_xy[0],boids_xy[1],boid_xy_velocities[0],boid_xy_velocities[1])


MC = 0.125 #defining a matching constant

def update_boids(boids):
    px,py,vx,vy=boids
    # Fly towards the middle
    for i in range(len(px)):
        for j in range(len(px)):
            vx[i]=vx[i]+(px[j]-px[i])*0.01/len(px)
    for i in range(len(px)):
        for j in range(len(px)):
            vy[i]=vy[i]+(py[j]-py[i])*0.01/len(py)
    # Fly away from nearby boids
    for i in range(len(px)):
        for j in range(len(px)):
            if (px[j]-px[i])**2 + (py[j]-py[i])**2 < 100:
                vx[i]=vx[i]+(px[i]-px[j])
                vy[i]=vy[i]+(py[i]-py[j])
    # Try to match speed with nearby boids
    for i in range(len(px)):
        for j in range(len(px)):
            if (px[j]-px[i])**2 + (py[j]-py[i])**2 < 10000:
                vx[i]=vx[i]+(vx[j]-vx[i])*MC/len(px)
                vy[i]=vy[i]+(vy[j]-vy[i])*MC/len(px)
    # Move according to velocities
    for i in range(len(px)):
        px[i]=px[i]+vx[i]
        py[i]=py[i]+vy[i]
