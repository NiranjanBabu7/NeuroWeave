import sys
import traceback
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List
import numpy as np
import torch
from transformers import GPT2Tokenizer, GPT2LMHeadModel

print("Starting app.py")

try:
    app = FastAPI()
    print("FastAPI app initialized")
except Exception:
    print("FastAPI initialization error:")
    traceback.print_exc()
    sys.exit(1)

try:
    tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
    model = GPT2LMHeadModel.from_pretrained("gpt2")
    model.eval()
    print("Model loaded successfully")
except Exception:
    print("Model loading error:")
    traceback.print_exc()
    sys.exit(1)

class SignalInput(BaseModel):
    audio_features: Optional[List[float]] = None
    bioelectric_features: Optional[List[float]] = None
    environment_features: Optional[List[float]] = None
    human_query: Optional[str] = None

def fuse_features(audio, bioelectric, env):
    all_feats = []
    if audio:
        all_feats.extend(audio)
    if bioelectric:
        all_feats.extend(bioelectric)
    if env:
        all_feats.extend(env)
    if not all_feats:
        return None
    return float(np.mean(all_feats))

@app.get("/")
async def root():
    print("Root endpoint called")
    return {"message": "API is running!"}

@app.post("/translate_species")
async def translate_species(input: SignalInput):
    print("translate_species endpoint called")
    try:
        prompt = "Species signals mean: "
        if input.audio_features or input.bioelectric_features:
            fused = fuse_features(input.audio_features, input.bioelectric_features, input.environment_features)
            if fused is not None:
                prompt += f"[{fused:.2f}] "
        if input.human_query:
            prompt += "Human asked: " + input.human_query + "\nAnswer: "
        else:
            prompt += "No human query.\nAnswer: "

        inputs = tokenizer.encode(prompt, return_tensors="pt")
        outputs = model.generate(
            inputs,
            max_length=50,
            do_sample=True,
            top_p=0.9,
            temperature=0.8,
            pad_token_id=tokenizer.eos_token_id
        )
        text = tokenizer.decode(outputs[0], skip_special_tokens=True)
        return {"translation": text}
    except Exception as e:
        print("Error in translate_species:")
        traceback.print_exc()
        raise HTTPException(status_code=500, detail="Internal server error during translation")

@app.post("/generate_species_signal")
async def generate_species_signal(input: SignalInput):
    print("generate_species_signal endpoint called")
    try:
        if input.human_query:
            signal = f"<species_signal>{input.human_query[::-1]}</species_signal>"
            return {"species_signal": signal}
        else:
            return {"species_signal": "<species_signal>none</species_signal>"}
    except Exception as e:
        print("Error in generate_species_signal:")
        traceback.print_exc()
        raise HTTPException(status_code=500, detail="Internal server error during signal generation")