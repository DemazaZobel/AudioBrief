
def text_classifier(transcription, tokenizer, model):
    print("====== classify start=====")

    prompt = [
        {
            "role": "system",
            "content": """You are an audio transcription classification system. Classify the entire recording into exactly ONE of the following categories.

          CATEGORIES:

          1. Lecture: A primarily instructional presentation where a speaker teaches or explains a subject to an audience.

          2. Meeting: A gathering where participants discuss matters, share updates, coordinate activities, make decisions, or conduct formal business through an organized group proceeding.
          3. Interview: A structured question-and-answer conversation between an interviewer and an interviewee, intended to gather information, opinions, or experiences.

          4. Podcast: An audio program intended for an audience, featuring conversations, commentary, storytelling, or discussions, often in an episodic format.

          5. Conference: An organized event centered on a subject or field, typically involving multiple presentations, sessions, or panels.

          6. General discussion: An informal or unstructured exchange of ideas and opinions without a clearly defined purpose associated with the other categories.

          CLASSIFICATION RULES:

          - Consider the entire recording, its purpose, structure, participants, and interactions.
          - A lecture primarily teaches; a meeting conducts shared business; a conference primarily shares knowledge through organized sessions.
          - An interview follows a defined question-and-answer structure; a general discussion is a more open exchange.
          - Base your decision on evidence in the transcription, not isolated keywords or assumptions.
           
           Reply only with the category and nothing else
          """
        },
        {
            "role": "user",
            "content": f"""Classify the following transcription using the system instructions.

            Transcription:
            {transcription}"""
        }
    ]

    inputs = tokenizer.apply_chat_template(
        prompt,
        return_tensors="pt",
        return_dict=True
    ).to("cuda")

    output = model.generate(
        **inputs,
        max_new_tokens=150,
        do_sample=False
    )

    input_length = inputs["input_ids"].shape[1]
    generated_tokens = output[:, input_length:]

    response = tokenizer.decode(
        generated_tokens[0],
        skip_special_tokens=True
    )
    if response:
      print("====== classify success=====")


    return response.strip()
