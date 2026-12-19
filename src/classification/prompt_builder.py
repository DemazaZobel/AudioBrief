def select_prompt(category):
   prompt ={
    "lecture" : """
      Focus on:
      - Main topic and learning objectives.
      - Key concepts and their explanations.
      - Important facts, examples, and supporting arguments.
      - Conclusions and major takeaways.
      """,
    "meeting" : """
    Focus on:
    - Meeting purpose and main topics discussed.
    - Important updates and contributions.
    - Decisions and agreements reached.
    - Action items, responsible people, and deadlines, if mentioned.
    - Unresolved issues and next steps.
    """,

    "interview" : """
    Focus on:
    - Interview purpose and participants.
    - Main questions asked.
    - Important answers and insights.
    - Relevant experiences, opinions, and examples.
    - Key conclusions or notable statements.
    """,

    "podcast" : """
    Focus on:
    - Main topics and themes.
    - Key ideas and opinions expressed.
    - Important arguments, stories, or examples.
    - Different perspectives shared by participants.
    - Main takeaways.
    """,

    "conference" : """
    Focus on:
    - Conference topic and purpose.
    - Main presentations, sessions, and speakers.
    - Key findings, ideas, and announcements.
    - Important discussions and different perspectives.
    - Major conclusions and takeaways.
    """,

    "general discussion" : """
    Focus on:
    - Main subject of the conversation.
    - Important ideas and opinions exchanged.
    - Points of agreement and disagreement.
    - Relevant examples and insights.
    - Overall conclusions or unresolved questions.
    """
    
   }
   print("====== catagory selection success=====")

   return prompt.get(category.lower(), "unkown category")