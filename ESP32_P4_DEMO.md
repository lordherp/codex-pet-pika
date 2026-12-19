# ESP32-P4 demo integration

This demo adapts the Pikachu v1 sprite atlas to the existing Codex Pet ESP32-P4
firmware without changing the firmware's 73-entry frame interface or its serial
protocol.

## What the fallback does

The supplied Pikachu sheet contains 57 animation frames (nine rows). The
firmware reserves 16 additional entries for directional-looking poses. This
converter fills those 16 entries with pointers to the first neutral idle frame.
They are valid LVGL image descriptors, not null pointers or uninitialized
memory. The normal animations remain real Pikachu artwork; only the 16
directional-look reactions are neutral.

## Generate the local firmware asset

Requirements: Python 3, FFmpeg (including `ffprobe`) on PATH, and the
`Coke1120/codex-pet-dev-board` project checkout.

From the Codex Pet project root, with this repository checked out alongside it
as `../codex-pet-pika`, run in PowerShell:

```powershell
python ..\codex-pet-pika\tools\convert_codex_pet_p4.py `
  --spritesheet ..\codex-pet-pika\spritesheet.webp `
  --output .\esp32-p4\main\pet_generated.c
```

The generated file is intentionally local. The Codex Pet project already
selects `pet_generated.c` automatically when it exists. Do not commit or
redistribute generated artwork unless you have the necessary rights.

Then build from an ESP-IDF 5.5.1 PowerShell environment using the project's
normal isolated P4 build procedure. The converter reports 57 decoded frames,
16 idle aliases, and the encoded image-byte total. A successful conversion is
not itself proof of a successful firmware build or physical display test.

## Limitations

- No real directional gaze is available until a compatible v2 atlas supplies
  the missing 16 look frames.
- The serial protocol, lifecycle states, animation timing, and firmware source
  remain unchanged.
- This repository contains the converter, not a generated firmware asset.
