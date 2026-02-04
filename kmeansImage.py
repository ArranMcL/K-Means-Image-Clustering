from PIL import Image
import random

print("Starting...")

k = 500
passes = 2
image = Image.open("lachie.jpg")
rgb_image = image.convert('RGB')
outputImage = Image.new(mode="RGB", size=(rgb_image.size[0], rgb_image.size[1]))

#Generate K nodes
class Node:
    def __init__(self):
        self.r = 0
        self.g = 0
        self.b = 0
        self.nodeMean = [0, 0, 0]
        self.nodePixels = 0
    
nodes = []
for i in range(k):
    nodes.append(Node())
    nodes[i].r = random.randint(0, 255)
    nodes[i].g = random.randint(0, 255)
    nodes[i].b = random.randint(0, 255)
    print(nodes[i].r, nodes[i].g, nodes[i].b)

print("Beginning image processing...")

#Until all nodes stay still
for loop in range(passes):

    print(str(loop) + "/" + str(passes) + "...")

    #Check each pixel and assign them a node
    for x in range(rgb_image.size[0]):
        for y in range(rgb_image.size[1]):
            r, g, b = rgb_image.getpixel((x, y))
            #print("Pixel Value:")
            #print(r, g, b)
            closestColour = 765
            addNode = 0
            for n in range(k):
                tempColour = (
                    (nodes[n].r - r) ** 2 +
                    (nodes[n].g - g) ** 2 +
                    (nodes[n].b - b) ** 2
                )
                if tempColour < closestColour:
                    closestColour = tempColour
                    addNode = n
            nodes[addNode].nodePixels += 1
            nodes[addNode].nodeMean[0] += r
            nodes[addNode].nodeMean[1] += g
            nodes[addNode].nodeMean[2] += b
            outputImage.putpixel( (x, y), (nodes[addNode].r, nodes[addNode].g, nodes[addNode].b))
            #if (loop == 9): print(addNode)

    #Check each node and asign them a new RGB based on the average RGB of their new pixels
    for n in nodes:
        if (n.nodePixels != 0):
            n.r = n.nodeMean[0] // n.nodePixels
            n.g = n.nodeMean[1] // n.nodePixels
            n.b = n.nodeMean[2] // n.nodePixels
            n.nodeMean = [1, 1, 1]
            n.nodePixels = 0
    
outputImage.show()
print("Complete!")