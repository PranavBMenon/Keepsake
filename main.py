from PIL import Image
import torch
from transformers import AutoProcessor,AutoModelForCausalLM
MODEL = "microsoft/Florence-2-base"
processor = AutoProcessor.from_pretrained(MODEL,trust_remote_code=True)
model = AutoModelForCausalLM.from_pretrained(MODEL,trust_remote_code=True,torch_dtype=torch.float32)
model.eval()
image_path="images/DJ.JPG"
image = Image.open(image_path).convert("RGB")
prompt="<MORE_DETAILED_CAPTION>"
inputs= processor(text=prompt,images=image,return_tensors='pt')
with torch.inference_mode():
    generated_ids = model.generate(**inputs,max_new_tokens=150,num_beams=2)
result = processor.batch_decode(generated_ids,skip_special_tokens=False)
description = processor.post_process_generation(result[0],task=prompt,image_size=(image.width,image.height))
print(description)



