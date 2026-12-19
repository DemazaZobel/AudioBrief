def summarize_text(transcription, prompt, tokenizer, text_model):
  print("====== summarization start=====")

  messages = [
    {
      "role": "system",
      "content": """You produce a summarization from transcripts in markdown format without code blocks.
       Follow these rules when summarizing:

        - Preserve important information and the original meaning.
        - Do not invent facts, names, decisions, or conclusions.
        - Remove repetition and irrelevant conversational details.
        - Use clear, organized, and concise language.
        - Include names, dates, numbers, and other specifics when relevant.
        - Distinguish confirmed decisions from suggestions and opinions.
        - Do not claim information is missing simply because it was not discussed.
        - Do not include role labels such as "assistant" in the generated summary.
      """
    },
    {
      "role": "user",
      "content": f"""
       Below is the transcription with the summarization instructions. {prompt},

       Transcription: {transcription}
      
      """
    }
  ]
  
  inputs = tokenizer.apply_chat_template(
        messages,
        return_tensors="pt",
        return_dict=True
    ).to("cuda")

  output = text_model.generate(
      **inputs,
      max_new_tokens=512,
      do_sample=False
  )

  input_length = inputs["input_ids"].shape[1]
  generated_tokens = output[:, input_length:]

  response = tokenizer.decode(
      generated_tokens[0],
      skip_special_tokens=True
  )
  if response:
    print("====== summarization success=====")

  return response.strip().removeprefix("assistant").strip()
