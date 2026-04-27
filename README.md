### Modem Decoder

**Name:** CHANDU SOMINENI
**Odin ID:** chandus

## Description

This program decodes a Bell 103 modem signal from an audio file and extracts the hidden ASCII message.

## How it works

- Reads the WAV file
- Detects two frequencies:
  - 2025 Hz → bit 0
  - 2225 Hz → bit 1
- Uses 300 baud (160 samples per bit)
- Groups bits into bytes (start + 8 data bits + stop)
- Converts to ASCII characters

## Output

The decoded message is saved in `MESSAGE.txt`.

## How to Run

```bash
python decode.py
```
