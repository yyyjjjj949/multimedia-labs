import soundfile as sf
import sounddevice as sd
import numpy as np


data, sample_rate = sf.read("music.wav")
duration_seconds = len(data) // sample_rate


print("▶正在播放原始音频")
sd.play(data, samplerate=sample_rate)
sd.wait()


new_data = []
for sec in range(duration_seconds):
    if sec % 2 == 0:
        start = sec * sample_rate
        end = (sec + 1) * sample_rate
        new_data.append(data[start:end])
new_data = np.concatenate(new_data)


sf.write("music_no_even_seconds.wav", new_data, sample_rate)
print("音频处理完成，已保存为 music_no_even_seconds.wav")


print("▶正在播放处理后音频")
sd.play(new_data, samplerate=sample_rate)
sd.wait()