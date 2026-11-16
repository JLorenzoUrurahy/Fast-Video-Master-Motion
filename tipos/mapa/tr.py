from faster_whisper import WhisperModel
import json
m=WhisperModel("small",device="cpu",compute_type="int8")
import soundfile as sf
audio,_=sf.read("audio16.wav",dtype="float32")
segs,_=m.transcribe(audio,language="pt",word_timestamps=True)
words=[]
for s in segs:
    print(f"[{s.start:.1f}-{s.end:.1f}] {s.text}")
    for w in s.words: words.append({"w":w.word.strip(),"s":round(w.start,2),"e":round(w.end,2)})
json.dump(words,open("words.json","w"),ensure_ascii=False)
