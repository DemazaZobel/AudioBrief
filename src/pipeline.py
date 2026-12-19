
from audio_validation.audio_processor import validate_audio
from transcription.transcriber import transcribe_audio
import classification.classifier as classifier
import classification.prompt_builder as prompt_builder
import summarization.summarizer as summarizer

def transcribe_and_classify(input_audio, tokenizer, model):
  is_valid, result = validate_audio(input_audio)

  if not is_valid:
        return result, ""

  transcription = transcribe_audio(result)
  
  category = classifier.text_classifier(transcription, tokenizer, model)
  category = category.split(".")[-1].strip()
  return category, transcription

def summarization(transcription, category, tokenizer, model):
  prompt = prompt_builder.select_prompt(category)
  summarized_text = summarizer.summarize_text(transcription, prompt, tokenizer, model)
  return summarized_text