# Learning module: frame timing, deterministic replay and evidence

**Audience:** teen/adult learners in an instructor-led technical literacy session  
**Duration:** 35–45 minutes  
**Prerequisites:** counting, simple number sequences and reading a timeline  
**Purpose:** understand why a repeatable timeline uses numbered frames rather than relying on wall-clock impressions.

## Learning outcomes

By the end, a learner can explain the difference between a frame number and a wall-clock timestamp, identify an ordered sequence, describe a checkpoint, and explain why an error-detection checksum does not prove who created a file.

## Session

### 1. Count the ticks (8 min)

The instructor gives each learner a short fictional event timeline with numbered ticks. Learners mark the order of events, then compare it with the same events described only as “a little later” or “almost at the same time”. Discuss why the numbered version is easier to repeat and compare.

### 2. Reconstruct a replay (10 min)

Pairs receive a small table of tick, player, sequence and action identifiers. They sort by tick and player, identify a duplicate player/tick, then identify a sequence number that moves backwards. The task is about careful evidence reading, not game tactics or simulated combat.

### 3. Checkpoint comparison (8 min)

The instructor shows two timelines with a checkpoint digest after selected ticks. Learners find the first checkpoint that differs. Discuss why a checkpoint points to a divergence location but does not explain the cause by itself.

### 4. Integrity versus trust (8 min)

Explain that CRC32 can detect many accidental changes to bytes, but anyone who can rewrite a file can also recompute the CRC. Learners classify statements as “corruption detected”, “identity verified” or “not established”. Emphasize that these are different claims.

### 5. Reflection (5 min)

Each learner writes one reason a repeated numbered timeline is useful, and one limitation of checksum evidence.

## Instructor safeguards

- Use fictional, neutral event labels; do not demonstrate physical techniques or contact drills through a replay example.
- Do not rank learners by reaction time, speed or motor performance.
- Make pair work optional and provide an individual worksheet alternative.
- Treat timing differences as observations, not as measures of personal worth or ability.

## Assessment

A learner meets the outcome when they correctly identify a duplicate tick/player pair, the first divergent checkpoint and the limitation of CRC32. This is a learning activity, not a test of athletic skill or a substitute for safeguarding policy.