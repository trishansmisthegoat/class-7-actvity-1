import cv2
#Load the image
image = cv2.imread('marvel spider man 2.jpeg')
#Resize the window to a specific size without resiszing the image
cv2.namedWindow('Loaded Image', cv2.WINDOW_NORMAL) #create a resizable window
cv2.resizeWndow('Loaded Image', 700, 600) # Set the window size to 700x600 (width x height)
# Display the image in the resized window
cv2.imshow('Loaded Image', image)
cv2.waitKey(0) # Wait for a key press 
cv2.destroyAllWindow() # Close the window
# Print image properties
print(f"Image Dimensions: {image.shape}") # Height, Width, Channels 