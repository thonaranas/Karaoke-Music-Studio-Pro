# Hypothetical JSON structure returned by WhisperX
whisperx_output = {
    "segments": [
        {
            "start": 12.50,
            "end": 14.50,
            "text": "Wise men say",
            "words": [
                {"word": "Wise", "start": 12.50, "end": 13.00},
                {"word": "men", "start": 13.10, "end": 13.70},
                {"word": "say", "start": 13.80, "end": 14.50}
            ]
        }
    ]
}

def format_time(seconds):
    """Converts seconds (e.g., 12.5) into LRC format [00:12.50]"""
    minutes = int(seconds // 60)
    secs = int(seconds % 60)
    hundredths = int(round((seconds % 1) * 100))
    return f"[{minutes:02d}:{secs:02d}.{hundredths:02d}]"

# Generate the Enhanced LRC string
lrc_lines = []
for segment in whisperx_output["segments"]:
    line_str = ""
    for i, w in enumerate(segment["words"]):
        word_time = format_time(w["start"])
        # The first word starts the line; subsequent words get inline timestamps
        if i == 0:
            line_str += f"{word_time}{w['word']}"
        else:
            line_str += f" {word_time}{w['word']}"
    lrc_lines.append(line_str)

full_lrc = "\n".join(lrc_lines)
print(full_lrc)
# Output: [00:12.50]Wise [00:13.10]men [00:13.80]say