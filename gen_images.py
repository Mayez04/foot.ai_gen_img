from diffusers import StableDiffusionPipeline
import torch
import json
import os
from PIL import Image

INPUT_JSONL = "affiches_prompts.jsonl"
IMAGE_DIR = "training_data"

os.makedirs(IMAGE_DIR, exist_ok=True)

pipe = StableDiffusionPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    torch_dtype=torch.float16
).to("cuda")

with open(INPUT_JSONL, "r", encoding="utf-8") as f:
    for line in f:
        entry = json.loads(line)
        match_id = entry["match_id"]
        prompt = entry["poster_prompt"]

        image = pipe(prompt, num_inference_steps=30).images[0]
        image.save(os.path.join(IMAGE_DIR, f"{match_id}.png"))

print("Images generated!")
