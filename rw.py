import random
import matplotlib.pyplot as plt

# Number of steps
num_steps = 1000

# Starting position
x, y = 0, 0

# Store positions
x_positions = [x]
y_positions = [y]

# Possible moves: right, left, up, down
moves = [(1, 0), (-1, 0), (0, 1), (0, -1)]

# Perform the random walk
for _ in range(num_steps):
    dx, dy = random.choice(moves)
    x += dx
    y += dy
    x_positions.append(x)
    y_positions.append(y)

# Plot the path
plt.figure(figsize=(8, 8))
plt.plot(x_positions, y_positions, linewidth=1)
plt.scatter(x_positions[0], y_positions[0], color='green', label='Start')
plt.scatter(x_positions[-1], y_positions[-1], color='red', label='End')
plt.title(f"2D Random Walk ({num_steps} steps)")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.grid(True)
plt.axis("equal")
plt.show()