from PIL import Image
import random

print("Starting...")

k = 2
passes = 10
image = Image.open("image.jpg")
rgb_image = image.convert('RGB')
outputImage = Image.new(mode="RGB", size=(rgb_image.size[0], rgb_image.size[1]))

#Generate K nodes
class Node: 
    nodeRGB = [random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)]
    nodeMean = [1, 1, 1]
    nodePixels = 1
    
nodes = [Node() for i in range(k)]

print("Beginning image processing...")

#Until all nodes stay still
for loop in range(passes):

    print(str(loop) + "/" + str(passes) + "...")

    #Check each pixel and assign them a node
    for x in range(rgb_image.size[0]):
        for y in range(rgb_image.size[1]):
            r, g, b = rgb_image.getpixel((x, y))
            closestColour = 765
            addNode = 0
            for n in range(k):
                tempColour = (nodes[n].nodeRGB[0] - r) + (nodes[n].nodeRGB[1] - g) + (nodes[n].nodeRGB[2] - b)
                if tempColour < closestColour:
                    closestColour = tempColour
                    addNode = n
            nodes[addNode].nodePixels += 1
            nodes[addNode].nodeMean[0] += r
            nodes[addNode].nodeMean[1] += g
            nodes[addNode].nodeMean[2] += b
            image.putpixel( (x, y), (nodes[n].nodeRGB[0], nodes[n].nodeRGB[1], nodes[n].nodeRGB[2]))

    #Check each node and asign them a new RGB based on the average RGB of their new pixels
    for n in range(k):
        nodes[n].nodeRGB[0] = nodes[n].nodeMean[0] // nodes[n].nodePixels
        nodes[n].nodeRGB[1] = nodes[n].nodeMean[1] // nodes[n].nodePixels
        nodes[n].nodeRGB[2] = nodes[n].nodeMean[2] // nodes[n].nodePixels
    
outputImage.show()
print("Complete!")