from PIL import Image
import torch
from transformers import Autoprocessor,AutoModelForCasualLM

img = Image.open('images.jpg')
print(img.size)


