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
    '''
    This function updates the position and velocity for a flock of birds
    
    '''
    x_position,y_position,x_velocity,y_velocity = boids
    # Fly towards the middle
    for i in range(len(x_position)):
        for j in range(len(x_position)):
            x_velocity[i]=x_velocity[i]+(x_position[j]-x_position[i])*0.01/len(x_position)
    for i in range(len(x_position)):
        for j in range(len(x_position)):
            y_velocity[i]=y_velocity[i]+(y_position[j]-y_position[i])*0.01/len(x_position)
    # Fly away from nearby boids
    for i in range(len(x_position)):
        for j in range(len(x_position)):
            if (x_position[j]-x_position[i])**2 + (y_position[j]-y_position[i])**2 < 100:
                x_velocity[i]=x_velocity[i]+(x_position[i]-x_position[j])
                y_velocity[i]=y_velocity[i]+(y_position[i]-y_position[j])



    # Try to match speed with nearby boids
    for i in range(len(x_position)):
        for j in range(len(x_position)):
            if (x_position[j]-x_position[i])**2 + (y_position[j]-y_position[i])**2 < 10000:
                x_velocity[i]=x_velocity[i]+(x_velocity[j]-x_velocity[i])*0.125/len(x_position)
                y_velocity[i]=y_velocity[i]+(y_velocity[j]-y_velocity[i])*0.125/len(x_position)
    # Move according to velocities
    for i in range(len(x_position)):
        x_position[i]=x_position[i]+x_velocity[i]
        y_position[i]=y_position[i]+y_velocity[i]
