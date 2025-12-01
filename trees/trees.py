"""This code produces a tree-like plot."""

from math import sin, cos
from matplotlib import pyplot as plt
# initial length of the tree
initial_length = 1
# shape of the whole tree
shape=[[0,1,0]]
plt.plot([0,0],[0,1])
# the number of the branches of the tree
number_of_branches=5
for i in range(number_of_branches):
    # shape ot the branch i of the tree
    shape_branch=[]
    for j in range(len(shape)): #loop over d
        shape_branch.append([shape[j][0]+initial_length*sin(shape[j][2]-0.1), shape[j][1]+initial_length*cos(shape[j][2]-0.1), shape[j][2]-0.1])
        shape_branch.append([shape[j][0]+initial_length*sin(shape[j][2]+0.1), shape[j][1]+initial_length*cos(shape[j][2]+0.1), shape[j][2]+0.1])
        plt.plot([shape[j][0], shape_branch[-2][0]],[shape[j][1], shape_branch[-2][1]])
        plt.plot([shape[j][0], shape_branch[-1][0]],[shape[j][1], shape_branch[-1][1]])
    shape=shape_branch
    initial_length*=0.6
# name the plot
plt.title("Tree Plot")
# name the x and y axes
plt.xlabel("horizontal")
plt.ylabel("vertical")
# save the plot as a png file
plt.savefig('tree.png')
