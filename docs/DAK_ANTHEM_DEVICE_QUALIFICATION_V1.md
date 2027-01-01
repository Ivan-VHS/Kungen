# DAK Anthem — Device Qualification Learning Module v1

## Audience and purpose

A practical module for engineers, maintainers and reviewers learning how mobile OS support is established. DAK Anthem is a mobile operating system designed for phones, tablets, foldables, rugged handhelds and other mobile classes. A product goal is not the same as a supported-device list.

## Learning outcomes

After completing this module, a learner can:

- Distinguish architecture (ARM64/x86_64/RISC-V) from device class (phone/tablet/foldable/handheld).
- Explain why a device profile needs exact model, board revision and SoC revision.
- Separate compile success, boot evidence, driver evidence and production qualification.
- Read hardware measurements without converting unknown values into pass.
- Explain secure image admission, signature verification, rollback and recovery.
- Identify unsafe universal-fallback claims and report unsupported hardware honestly.

## Lesson flow

1. Read the DAK Anthem product and implementation-status documents.
2. Compare a profile-only build plan with a physically qualified device profile.
3. Inspect a sample qualification receipt and identify missing display, touch, radio or suspend/resume evidence.
4. Review a signed-image receipt and explain why signature validity does not prove device compatibility.
5. Complete the assessment questions in the companion JSON file.

## Safeguarding and safety

This module teaches evidence review and release reasoning. It does not instruct learners to unlock a bootloader, bypass platform security, flash unknown images, modify modem firmware or write protected partitions. Practice uses synthetic profile data only. Never put IMEI, serial numbers, credentials or personal location in shared fixtures.

## Completion standard

A learner passes when they correctly separate product intent from implementation status, identify an unsupported exact model, and state what evidence is missing before a device can be called supported.
