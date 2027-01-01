# Kungen: instructional media quality lane

Project-aware prompts and technical checks for karate teaching plates, movement GIFs, lesson clips and narration.

## Use

```bash
python media_generation/prompt_builder.py --modality image --brief "Show a full-body stance with correct alignment and foot direction"
python media_generation/prompt_builder.py --modality gif --brief "Illustrate one controlled kihon movement" --motion "Preparation, execution, recovery"
python media_generation/prompt_builder.py --modality video --brief "Demonstrate a supervised partner drill"
python media_generation/prompt_builder.py --modality audio --brief "Clear instructor narration with subtle timing cues"
python media_generation/quality_gate.py
python -m unittest discover -s tests -p 'test_media_generation*.py' -v
```

## Instructional accuracy

Generated images and animations are aids, not authority. Instructor review must verify posture, stance width, alignment, guard, distance, timing and safety. Video should show controlled practice in an appropriate environment. Narration must be intelligible and music must not mask commands.

The quality gate checks provenance, SHA-256, safe file paths and available media metadata. A human instructor approves technique and educational correctness.
