import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

tokenizer = AutoTokenizer.from_pretrained(r"C:\Users\dswar\Downloads\Synthetic Clinical Text generation Project\model\text generator")
model = AutoModelForCausalLM.from_pretrained(r"C:\Users\dswar\Downloads\Synthetic Clinical Text generation Project\model\text generator")

tokenizer.pad_token = tokenizer.eos_token

def generate_text(prompt, max_length=50):
    inputs = tokenizer(prompt, return_tensors="pt")
    outputs = model.generate(**inputs, max_length=max_length)
    return tokenizer.decode(outputs[0], skip_special_tokens=True)
