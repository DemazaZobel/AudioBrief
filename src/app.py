import gradio as gr
from models.text_model import load_text_model
from pipeline import transcribe_and_classify, summarization


tokenizer, model = load_text_model()

def transcribe_audio(audio):
    return transcribe_and_classify(audio, tokenizer, model)

def generate_summary(transcription, category):
    return summarization(transcription, category, tokenizer, model)


with gr.Blocks(
    theme=gr.themes.Soft(
        primary_hue="indigo",
        secondary_hue="slate",
        neutral_hue="slate"
    ),
    css="""
    .gradio-container {
        max-width: 1100px !important;
        margin: auto !important;
    }
    .main-header {
        text-align: center;
        padding: 30px 10px 20px;
    }
    .main-header h1 {
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 8px;
    }
    .main-header p {
        color: #64748b;
        font-size: 1rem;
    }
    .section-title {
        font-size: 1.15rem;
        font-weight: 600;
        margin-bottom: 10px;
    }
    .action-btn {
        min-height: 48px;
        font-weight: 600;
    }
    """
) as demo:

    gr.HTML("""
        <div class="main-header">
            <h1> AudioBrief</h1>
            <p>Transform your audio into organized, meaningful insights.</p>
        </div>
    """)

    with gr.Column():
        gr.Markdown("### 01 · Upload your audio")

        audio = gr.Audio(
            type="filepath",
            label="Audio file",
            sources=["upload"]
        )

        with gr.Row():
            transcribe_btn = gr.Button(
                "Transcribe & Classify",
                variant="primary",
                elem_classes="action-btn"
            )
            category = gr.Textbox(
                label="Detected Category",
                interactive=False,
                scale=1
            )

    gr.Markdown("---")

    with gr.Row(equal_height=True):

        with gr.Column(scale=1):
            gr.Markdown("### 02 · Transcription")
            transcription = gr.Textbox(
                label="Recognized speech",
                lines=16,
                placeholder="Your transcription will appear here..."
            )

        with gr.Column(scale=1):
            gr.Markdown("### 03 · Summary")
            display_summary = gr.Markdown(
                "Your generated summary will appear here."
            )

    summarize_btn = gr.Button(
        "Generate Summary",
        variant="primary",
        elem_classes="action-btn"
    )

    transcribe_btn.click(
        fn=transcribe_audio,
        inputs=audio,
        outputs=[category, transcription]
    )

    summarize_btn.click(
        fn=generate_summary,
        inputs=[transcription, category],
        outputs=display_summary
    )

demo.launch(server_name="0.0.0.0", server_port=7860)
