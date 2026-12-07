#Program simulates a robotic arm transformation using matrix multiplication.
#Multiply a matrix of joint positions (coordinates) with a transformation matrix and print the new coordinates

import math

#Function for matrix multiplication
def multiply_matrices(A, B):
  result = [[0 for _ in range(len(B[0]))] for _ in range(len(A))]
  for i in range (len(A)): #rows of A
    for j in range (len(B[0])): #columns of B
      for k in range (len(B)): #columns of A / Rows of B
        result[i][j] += A[i][k] * B[k][j]
  return result

#Define joint positions (homogeneous coordinates: [x, y, z, l])
joints = [
  [0, 0, 0, 1],   #Base
  [2, 0, 0, 1],   #Joint 1
  [4, 1, 0, 1],   #Joint 2
  [6, 1, 0, 1]    #End-effector
]

print("Original Joint Coordinates:")
for row in joints:
  print(row)

#Transformation matrix: rotate 90 around z-axis + translate (1, 2, 0)
theta = math.radians(90)
cos_t = round(math.cos(theta), 5)
sin_t = round(math.sin(theta), 5)

transformation_matrix = [
  [cos_t, -sin_t, 0, 1],
  [sin_t,  cos_t, 0, 2],
  [0,       0,    1, 0],
  [0,       0,    0, 1]]

print("\nTransformation Matrix:")
for row in transformation_matrix:
  print(row)

#Apply transformation: Joints x Transformation^T
# (we'll transpose transformation_matrix for correct multiplication)
transposed_T = [[transformation_matrix[j][i] for j in range(4)] for i in range (4)]

new_joints = multiply_matrices(joints, transposed_T)

print("\nNew Joint Coordinates after Transformation:")
for row in new_joints:
  print(row)