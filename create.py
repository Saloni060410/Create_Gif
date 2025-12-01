import imageio.v3 as iio

files=['g1.png','g2.png','g3.png','g4.png','g5.png','g6.png','g7.png','g8.png','g9.png','g10.png','g11.png','g12.png','g13.png','g14.png','g15.png']

images=[]

for x in files:
    images.append(iio.imread(x))

iio.imwrite('dance.gif',images,duration=200,loop=0)

# 'dance.gif': This is the name you want to give to your new GIF file.
# images: The list containing the image data.
# duration = 300: How long each picture should show in the GIF, in milliseconds.
# loop = 0: How many times the GIF should repeat (0 means it keeps looping forever).

