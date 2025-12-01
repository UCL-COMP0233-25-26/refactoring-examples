"""
A deliberately bad implementation of 
[Boids](http://dl.acm.org/citation.cfm?doid=37401.37406)
for use as an exercise on refactoring.
This code simulates the swarming behaviour of bird-like objects ("boids").
"""

from matplotlib import pyplot as plt
from matplotlib import animation
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

class BoidFlock:
    def __init__(self, num_boids=50):
        self.num_boids = num_boids
        
        # Physics Constants (extracted from the magic numbers in the bad code)
        self.SEPARATION_DIST = 100   # Distance to trigger separation
        self.ALIGNMENT_DIST = 10000  # Distance to trigger alignment
        self.COHESION_STRENGTH = 0.01
        self.ALIGNMENT_STRENGTH = 0.125
        
        self.positions = np.zeros((num_boids, 2))
        self.positions[:, 0] = np.random.uniform(-450, 50, num_boids)  
        self.positions[:, 1] = np.random.uniform(300, 600, num_boids)  

        self.velocities = np.zeros((num_boids, 2))
        self.velocities[:, 0] = np.random.uniform(0, 10, num_boids)   
        self.velocities[:, 1] = np.random.uniform(-20, 20, num_boids)  

    def update(self):
        """Updates the velocity and position of all boids for one time step."""
        
        diff_matrix = self.positions[:, np.newaxis, :] - self.positions[np.newaxis, :, :]
        # dist_sq_matrix shape: (50, 50) -> squared distance between every pair
        dist_sq_matrix = np.sum(diff_matrix**2, axis=2)

        center_of_mass = np.mean(self.positions, axis=0)
        cohesion_vector = (center_of_mass - self.positions) * self.COHESION_STRENGTH
        
        separation_mask = (dist_sq_matrix < self.SEPARATION_DIST) & (dist_sq_matrix > 0)
        
        separation_vector = -np.sum(diff_matrix * separation_mask[:, :, np.newaxis], axis=1)

        alignment_mask = (dist_sq_matrix < self.ALIGNMENT_DIST) & (dist_sq_matrix > 0)
        
        # Calculate average velocity differences
        vel_diff_matrix = self.velocities[:, np.newaxis, :] - self.velocities[np.newaxis, :, :]
        # We want (other_vel - self_vel), which is exactly what vel_diff_matrix holds for [i, j]
        alignment_vector = np.sum(vel_diff_matrix * alignment_mask[:, :, np.newaxis], axis=1)
        alignment_vector *= self.ALIGNMENT_STRENGTH / self.num_boids

        self.velocities += cohesion_vector + separation_vector + alignment_vector
        self.positions += self.velocities

def animate(frame, flock, scatter_plot):
    flock.update()
    scatter_plot.set_offsets(flock.positions)

# --- Main Execution ---
if __name__ == "__main__":
    # Create the simulation object
    flock = BoidFlock(num_boids=50)

    # Setup the plot
    fig = plt.figure(figsize=(8, 6))
    ax = plt.axes(xlim=(-500, 1500), ylim=(-500, 1500))
    scatter_plot = ax.scatter([], [])

    # Run animation
    anim = animation.FuncAnimation(
        fig, 
        animate, 
        fargs=(flock, scatter_plot), 
        frames=50, 
        interval=50
    )
    
    plt.show()