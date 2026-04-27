import numpy as np
from scipy.io import wavfile
FS = 48000
BIT_SAMPLES = 160

FREQ_0 = 2025  
FREQ_1 = 2225  

def tone_power(samples, freq):
    n = np.arange(len(samples))
    angle = 2 * np.pi * freq * n / FS

    cos_ref = np.cos(angle)
    sin_ref = np.sin(angle)

    I = np.dot(samples, cos_ref)
    Q = np.dot(samples, sin_ref)

    return I**2 + Q**2

fs, data = wavfile.read("message.wav")

data = data.astype(np.float32) / 32768.0

bits = []
for i in range(0, len(data), BIT_SAMPLES):
    block = data[i:i+BIT_SAMPLES]

    if len(block) < BIT_SAMPLES:
        break

    power0 = tone_power(block, FREQ_0)
    power1 = tone_power(block, FREQ_1)

    bit = 1 if power1 > power0 else 0
    bits.append(bit)
message = ""
i = 0

while i + 10 <= len(bits):
    frame = bits[i:i+10]

    start_bit = frame[0]
    data_bits = frame[1:9]
    stop_bit = frame[9]
    if start_bit != 0 or stop_bit != 1:
        i += 1
        continue

    value = 0
    for j, bit in enumerate(data_bits):
        value |= (bit << j) 

    message += chr(value)
    i += 10
print(message)
with open("MESSAGE.txt", "w") as f:
    f.write(message)