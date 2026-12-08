# make_star.py: generate G-code for a star
import math

cx, cy, r_out, r_in = 100, 100, 80, 32
points = []
for i in range(10):
    r = r_out if i % 2 == 0 else r_in
    a = math.radians(90 + i * 36)
    points.append((cx + r * math.cos(a), cy + r * math.sin(a)))

with open("drawing.gcode", "w") as f:
    f.write("G90 ; absolute positions\nM5 ; pen up\n")
    f.write("G0 X%.2f Y%.2f\nM3 ; pen down\n" % points[0])
    for x, y in points[1:] + points[:1]:
        f.write("G1 X%.2f Y%.2f F1500\n" % (x, y))
    f.write("M5\nG28\n")
