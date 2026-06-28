from faster_whisper import WhisperModel

model = WhisperModel(
    "small",              # small ~1.5GB VRAM - an toàn nhất cho 3GB
    device="cuda",
    compute_type="float16"  # float16 tiết kiệm VRAM + nhanh
)

segments, info = model.transcribe(
    r"C:\Users\pc\Desktop\shin\tiktok_cmt\snaptik.vn_7654596536411671829.mp4",
    language="vi",
    beam_size=1,
    best_of=1,
    vad_filter=True,
    vad_parameters=dict(min_silence_duration_ms=500),
    condition_on_previous_text=False,
    temperature=0
)

for segment in segments:
    print(segment.text)