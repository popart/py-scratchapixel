from PIL import Image, ImageDraw

IMG_SIZE = 512

# canvas (default color black)
canvas = Image.new(mode="RGB", size=(IMG_SIZE, IMG_SIZE))
draw = ImageDraw.Draw(canvas)

# a 2x2x2 cube
CUBE_CORNERS = [
    (-1, -1, -5),
    (-1, 1, -5),
    (1, 1, -5),
    (1, -1, -5),
    (-1, -1, -3),
    (-1, 1, -3),
    (1, 1, -3),
    (1, -1, -3),
]

for corner in CUBE_CORNERS:
    # project onto a 2d screen (z=1)
    p_proj = (corner[0] / -corner[2], corner[1] / -corner[2])

    #shift coordinates so that (0,0) is in the corner, (1,1) is opposite corner
    p_proj_norm = ((1 + p_proj[0]) / 2, (1 + p_proj[1]) / 2)

    # rasterize onto the canvas
    raster_proj = (p_proj_norm[0]*IMG_SIZE, p_proj_norm[1]*IMG_SIZE)

    draw.circle(raster_proj, fill="white", radius=2)


canvas.show()
