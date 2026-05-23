from huggingface_hub import InferenceClient
from datetime import datetime
from PIL import Image
from config import HF_API_KEY

MODELS=[
    
"ByteDance/SDXL-Lightning",

"stabilityai/stable-diffusion-xl-base-1.0",

"stabilityai/sdxl-turbo",

"runwayml/stable-diffusion-v1-5",
]

client=InferenceClient(api_key=HF_API_KEY)
print(f"primary model{MODELS[0]}")
print("exit to quit")

while True:
    prompt=input("enter prompt:")
    if prompt.lower()=="exit":
        break
    if not prompt:
        continue
    print("generating...")
    image=None
    for model in MODELS:
        try:
            image=client.text_to_image(prompt,model=model)
            break
        except Exception:
            print("executing next...")
            continue
    if image:
        timestamp=datetime.now().strftime("%Y%m%d_%H%M%S")
        filename=f"generated_{timestamp}.png"
        image.save(filename)
        print("saved",filename)
        image.show()
    else:
        print("error")
print("Really bad bye nobody wants to see you again hope you dont come back have a bad rest of your day!")