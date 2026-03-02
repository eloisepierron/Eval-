from PIL import Image #to manipulate images
import matplotlib #to display the image and capture clicks
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
import numpy as np #for calculations

def positions(img): #Function for to select two points on the image
    
    fig, ax = plt.subplots()
    ax.imshow(img)                     
    ax.axis('off')
   
    ax.set_title("Click on the left") #First point selection
    fig.canvas.draw()
    plt.show(block=False)
    x1, y1 = fig.ginput(1, timeout=-1)[0]
    ax.plot(x1, y1, 'gx')
    fig.canvas.draw()
   
    ax.set_title("Click on the right") #Seconde point selection
    fig.canvas.draw()
    x2, y2 = fig.ginput(1, timeout=-1)[0]
    ax.plot(x2, y2, 'gx')
    fig.canvas.draw()
    plt.close(fig) #Window closing
   
    return (x1, y1), (x2, y2)


def straighten(img): #Image correction function
   
    c1, c2 = positions(img) #Getting the two clicked points
   
    angle = np.degrees(np.arctan2(c2[1]-c1[1], c2[0]-c1[0])) #Calculating the angle
    print("Angle =", angle)
 
    rotated_img = img.rotate(angle, expand=False) #Rotation of the image with the calculated angle
    return rotated_img


if __name__ == "__main__": #Main program
    img = Image.open('/Users/eloisepierron/Documents/semestre 6/IA/planes/plane1.jpg') #Loading image
 
    img = img.rotate(45, expand=False)

    straight = straighten(img)
    plt.imshow(straight)   

    plt.figure() #Displaying the final result
    plt.imshow(straight)         
    plt.axis('off')
    plt.title("Straighten image")
    plt.show()