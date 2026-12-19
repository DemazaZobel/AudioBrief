import config 
from transformers import AutoTokenizer, AutoModelForCausalLM, TextStreamer, BitsAndBytesConfig
import torch 

def load_text_model():
  print("====== load started=====")

  quant_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_use_double_quant=True,
    bnb_4bit_compute_dtype=torch.float16,
    bnb_4bit_quant_type="nf4"

  )

  tokenizer = AutoTokenizer.from_pretrained(config.LLAMA)
  tokenizer.pad_token = tokenizer.eos_token
  llama_model = AutoModelForCausalLM.from_pretrained(config.LLAMA, device_map="auto", quantization_config=quant_config)
  if llama_model:
    print("====== load success=====")

  return tokenizer, llama_model
