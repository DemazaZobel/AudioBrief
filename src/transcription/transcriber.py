from transformers import pipeline
import torch
import config
import audio_validation.audio_processor as audio_processor

pipe = pipeline("automatic-speech-recognition",
                model= config.WHISPER,
                dtype=torch.float16,
                device='cuda',
                return_timestamps=True
               )

def transcribe_audio(audio):
  print("====== transcription started=====")

  result = pipe(audio, generate_kwargs={"language": "english"})
  transcription =result["text"]
  if transcription:
    print("====== transcription success=====")
  return transcription 

