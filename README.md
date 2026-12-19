# AudioBrief

**AudioBrief** is an AI-powered audio processing application that transforms audio recordings into structured, useful information. It transcribes audio, identifies the type of conversation or recording, and generates context-aware summaries.

The application combines OpenAI Whisper for speech recognition with Meta Llama for classification and summarization, all through a Gradio interface.
![AudioBrief interface](assets/screenshot1.png)
![AudioBrief interface](assets/screenshot2.png)

## Features

- **Audio validation:** Checks supported formats, file size, and recording duration.
- **Speech transcription:** Uses Whisper Large-v3-Turbo to convert speech into text.
- **Content classification:** Categorizes recordings into Lecture, Meeting, Interview, Podcast, Conference, or General Discussion.
- **AI summarization:** Generates context-aware summaries using Llama 3.1 8B Instruct.
- **Interactive interface:** Provides a simple Gradio interface for uploading audio, viewing transcriptions, and generating summaries.
- **GPU acceleration:** Uses 4-bit model quantization to reduce the memory required by the language model.

## Architecture

![AudioBrief Architecture](assets/architecture.png)

The application follows a modular pipeline:

1. **Audio validation:** Checks the uploaded recording before processing.
2. **Transcription:** Whisper converts the audio into text.
3. **Classification:** The language model identifies the recording category.
4. **Summarization:** The model generates a summary based on the transcription and its category.
5. **Presentation:** Gradio displays the results.

## Tech Stack

| Component | Technology |
|---|---|
| Language | Python 3.13 |
| Dependency management | uv |
| Speech recognition | OpenAI Whisper Large-v3-Turbo |
| Language model | Meta Llama 3.1 8B Instruct |
| Model framework | Hugging Face Transformers |
| Quantization | BitsAndBytes (4-bit) |
| Deep learning | PyTorch |
| Interface | Gradio |
| Audio processing | FFmpeg |

## Project Structure

```text
AudioBrief/
│
├── assets/
│   └── architecture.png
│
├── src/
│   ├── audiobrief/
│   │   └── __init__.py
│   │
│   ├── audio_validation/
│   │   └── audio_processor.py
│   │
│   ├── classification/
│   │   ├── classifier.py
│   │   └── prompt_builder.py
│   │
│   ├── models/
│   │   └── text_model.py
│   │
│   ├── summarization/
│   │   └── summarizer.py
│   │
│   ├── transcription/
│   │   └── transcriber.py
│   │
│   ├── app.py
│   ├── config.py
│   └── pipeline.py
│
├── .gitignore
├── .python-version
├── pyproject.toml
├── uv.lock
└── README.md
```

## Requirements

- Python 3.13 or later
- [uv](https://docs.astral.sh/uv/)
- A compatible NVIDIA GPU and CUDA environment are recommended for the current 4-bit BitsAndBytes model-loading configuration.
- FFmpeg installed and available on your system.
- Hugging Face account with access to the gated Llama model.

**Models used:**

| Model | Purpose |
|---|---|
| `openai/whisper-large-v3-turbo` | Audio transcription |
| `meta-llama/Llama-3.1-8B-Instruct` | Classification and summarization |

The Llama model is gated. You must request and obtain access through Hugging Face before downloading it.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/DemazaZobel/AudioBrief
cd AudioBrief
```

### 2. Install dependencies

Install uv if you do not already have it:

```bash
pip install uv
```

Synchronize the project dependencies:

```bash
uv sync
```

This installs the dependencies specified in `pyproject.toml` and uses `uv.lock` to keep the environment reproducible.

### 3. Set up Hugging Face authentication

Request access to the Llama model:

https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct

After access is granted, authenticate:

```bash
uv run hf auth login
```

Follow the prompt to enter your Hugging Face access token. Do not commit your token or `.env` file to GitHub.

### 4. Run the application

```bash
uv run src/app.py
```

Open the local Gradio address displayed in your terminal:

```text
http://localhost:7860
```

## Running on Google Colab

AudioBrief was also developed and tested in Google Colab using a GPU-backed runtime.

A useful lesson from development was that installing dependencies directly inside a Google Drive-mounted folder can be significantly slower because of Drive's filesystem behavior.

For a smoother setup:

1. Clone or copy the project into Colab's local `/content` directory.
2. Navigate to the project directory.
3. Run `uv sync` locally rather than inside the mounted Drive folder.
4. Authenticate with Hugging Face.
5. Launch the application.

Example:

```bash
cd /content/AudioBrief

uv sync

uv run hf auth login

uv run src/app.py
```

To open the Gradio interface from a Colab notebook cell:

```python
from google.colab import output

output.serve_kernel_port_as_window(7860)
```

**Note:** Colab's `/content` storage is temporary. Keep a backup of your project in Google Drive or GitHub.

## Supported Audio

| Setting | Supported values |
|---|---|
| Formats | MP3, WAV, M4A, FLAC |
| Maximum file size | 50 MB |
| Maximum duration | 30 minutes |

## Development Notes and Troubleshooting

Building AudioBrief involved resolving several environment and integration issues.

### Dependency installation on Google Drive

Installing dependencies inside a mounted Drive directory was unusually slow. Moving the project to `/content/AudioBrief` and installing dependencies there made the process significantly faster.

### Python import paths

Some modules initially used imports such as `from src...`, which caused import errors when launching the application directly.

The imports were corrected to use the module paths relative to the `src` directory. The application is launched from the project root using:

```bash
uv run src/app.py
```

### Hugging Face authentication

The Llama model initially returned an authorization error because it requires gated model access.

The issue was resolved by requesting model access and authenticating with Hugging Face.

### Accessing Gradio in Colab

The application binds to `0.0.0.0:7860`. When running remotely in Colab, the address printed in the terminal is not necessarily directly accessible from your local browser. Colab's port-forwarding utility can expose the running interface.

## Roadmap

Potential future improvements:


- Speaker diarization.
- Timestamp-based transcript navigation.
- Transcription and summarization evaluation.
- Downloadable reports.
- Deployment for broader access.
