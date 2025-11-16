'''
Exercise (Fill-in-the-blanks — Positional Parameters Only)
The function below takes six positional parameters, applies translation and scaling, and returns the transformed coordinates:

def transform_point(x, y, dx, dy, sx, sy):
    return ((x + dx) * sx, (y + dy) * sy)


Requirements:
1 Call the function once using literal values in the correct order (x, y, dx, dy, sx, sy).
2 Call the function again using individual variables (do not use any unpacking like *).
3 Loop through a list of points and call the function on each point:
    Access elements using indexing (e.g., pts[i][0])
    Do not unpack with (x, y)
4 Show what happens if the positional order is incorrect by swapping (dx, dy) and (sx, sy).

Fill in the blanks in the code below:
'''


def transform_point(x, y, dx, dy, sx, sy):
    return ((x + dx) * sx, (y + dy) * sy)


# (a) Call using literal values in correct positional order
# use some random values such as 2, 3, 1, -1, 2, 0.5
print(transform_point(2, 3, 1, -1, 2, 0.5))

# (b) Call using individual variables (no unpacking)
p_x, p_y = 4, -2
dx, dy = 3, 1
sx, sy = 0.5, 2
print(transform_point(p_x, p_y, dx, dy, sx, sy))

# (c) Loop through a list of points (use indexing, no unpacking)
pts = [(0, 0), (1, 2), (-1, 4)]
for i in range(len(pts)):
    x = pts[i][0]
    y = pts[i][1]
    print(x, y)

# Wrong order example: swap (dx, dy) with (sx, sy)
wrong = transform_point(p_x, p_y, sx, sy, dx, dy)
print("wrong order ->", wrong)
