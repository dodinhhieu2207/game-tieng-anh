# Original shared answer emotes

Original built-in imagegen sheets generated2026-12-08 for this learning app; no third-party mascot or site asset copied. Six complete connected poses per reaction, native sources retained under sources. Correct clap contact is third pose; retry is curious and inviting, not sad or punitive.

`tools/export_shared_emotes.py` keeps uniform512x512 cell registration and exports native frames,256px nonlooping GIFs and alpha idle/final WebP. GIF binary transparency uses an explicit alpha threshold; true alpha is retained in native PNG/stills. Palette shared across all poses to avoid flicker. Timings/anchors/SFX contact offsets are in emotes.js and manifest.json.

`contact.wav` files are original seeded procedural quiet chimes made by that export script, not copied voice/audio. Existing games' compatible correct/retry SFX remain where already paired; their original provenance is retained in assets/playful-foley or the relevant game credits. No duplicate new sound is added to a legacy SFX play. Higgs speech is preserved and never replaced with browser speech.

Original prompts specify: a rounded golden-yellow five-point star with friendly navy eyes and connected mitten arms, no legs/props/text, uniform3x2 transparent six-pose sheet. Correct progresses open hands -> hands inward -> one actual clap -> separate -> lower -> idle. Retry progresses relaxed smile -> curious left tilt -> gentle right turn -> return -> welcoming hand -> idle. Full prompt records are in prompts.json.
