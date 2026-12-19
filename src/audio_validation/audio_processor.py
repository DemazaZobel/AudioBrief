import ffmpeg
from config import MAX_FILE_SIZE, MAX_DURATION, AUDIO_FORMATS


def validate_audio(input_audio):
    print("====== validating audio ======")
    # Extract file extension
    file_extension = input_audio.rsplit(".", 1)[-1].lower()

    # Check file format
    if file_extension not in AUDIO_FORMATS:
        return False, "Invalid file format"

    # Extract audio metadata
    try:
      probe = ffmpeg.probe(input_audio)
      format_info = probe["format"]
      streams = probe["streams"]
    except ffmpeg.Error:
      return False, "Unable to read audio file"

    duration = float(format_info["duration"]) / 60
    size = int(format_info["size"])

    # Check whether the file contains an audio stream
    has_audio = False

    for stream in streams:
        if stream.get("codec_type") == "audio":
            has_audio = True
            break

    if not has_audio:
        return False, "No audio stream found"

    # Check duration
    if duration > MAX_DURATION:
        return False, "Audio duration exceeds the 30-minute limit"

    # Check file size
    if size > MAX_FILE_SIZE:
        return False, "File size exceeds the 50 MiB limit"

    return True, input_audio


# Test
