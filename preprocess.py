from PIL import Image
import numpy as np

def preprocess_image(image_path):

    img = Image.open(image_path)

    # grayscale
    img = img.convert("L")

    # resize
    img = img.resize((28,28))

    # numpy
    img = np.array(img)

    # normalize
    img = img.astype("float32") / 255.0

    # reshape
    img = img.reshape(1,28,28,1)

    return img