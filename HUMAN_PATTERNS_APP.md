# Human Patterns: Tap-Based Life Logger

> A low-noise sampling system for the continuous signal that is human conscious experience.

---

## Core Philosophy

### The Measurement Problem

Every existing life-tracking app commits the same fundamental error: **the act of measurement corrupts the signal being measured.**

```
Traditional App Flow:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

   [Your emotional state: feeling anxious]
            │
            ▼
   Open app (context switch, pull out of moment)
            │
            ▼
   See UI: colors, animations, "You're on a 5-day streak!"
            │
            ▼
   Read prompts, scroll options, process visual stimuli
            │
            ▼
   State is now CONTAMINATED by the app experience
            │
            ▼
   Log what you NOW feel (not what you FELT)
            │
            ▼
   Garbage data dressed up as insight

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

This is the Heisenberg problem applied to introspection. The probe changes the system. A hot thermometer doesn't measure water temperature—it measures the average of water and thermometer.

### The Zero-UI Probe

Human Patterns inverts the design goal. Instead of "engaging user experience," we optimize for **signal preservation**:

```
Human Patterns Flow:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

   [Your emotional state: feeling anxious]
            │
            ▼
   Tap tap tap (instinctive, no reading, no thinking)
            │
            ▼
   Haptic confirms, done in 3 seconds
            │
            ▼
   State captured BEFORE contamination
            │
            ▼
   Clean signal

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

This isn't a "mood tracker app." It's a **scientific instrument** for sampling conscious experience with minimal observer effect.

### Why Binary is the Right Primitive

Binary encoding isn't a limitation—it's **information-theoretically optimal** for subjective human data:

**The Resolution vs. Noise Tradeoff:**

| Scale | Problem | Result |
|-------|---------|--------|
| 1-10 | "Is this a 6 or a 7?" | The question itself creates noise |
| 1-100 | Absurd precision for subjective states | Pure noise, no signal |
| 0-3 | "Bad, meh, good, great" | Instinctive bucketing, no deliberation |
| 0-1 | "Did or didn't" | Zero ambiguity for binary events |

Humans are bad at distinguishing more than 4-5 levels of any internal state. A 4-point scale (2 bits) matches cognitive resolution. More precision just measures indecision, not reality.

**The constraint is the feature.** By capping at 4 states, you:
- Eliminate decision paralysis
- Force consistent categorization over time
- Capture actual variance, not noise
- Enable instinctive, sub-second responses

---

## The Problem (Practical)

**People don't track their lives because tracking is tedious.**

- Apps require too many taps, screens, and decisions
- By the time you log something, the moment has passed
- Visual stimulation (colors, messages, gamification) contaminates state
- Inconsistent logging = useless data
- No consistency = no patterns discovered

**The insight:** If logging takes more than 5 seconds, or requires reading anything, people won't do it consistently. And inconsistent data is worse than no data—it creates false patterns.

---

## The Solution

**Ultra-fast tap counting with zero visual processing.**

Instead of:
```
Open app → Navigate → Read prompt → Select dropdown → Pick value → Confirm → Repeat
(30+ seconds, 10+ taps, cognitive contamination)
```

We do:
```
Raise wrist → Tap 3 times → Pause → Tap 2 times → Pause → Done
(5-8 seconds, 5 taps, signal preserved)
```

The number of taps = the value. A short pause (~1 second) confirms and advances. No reading required after initial learning.

---

## How It Works

### Input Flow

```
┌─────────────────────────────────────────────────────────────┐
│                                                             │
│  1. Trigger (complication tap / wrist raise / notification) │
│                           ↓                                 │
│  2. Screen shows: "Energy?" (or just icon after learning)   │
│                           ↓                                 │
│  3. User taps screen 3 times (meaning: high energy)         │
│                           ↓                                 │
│  4. ~1 second pause (no taps)                               │
│                           ↓                                 │
│  5. Value "3" recorded, haptic confirms, shows: "Mood?"     │
│                           ↓                                 │
│  6. User taps 2 times                                       │
│                           ↓                                 │
│  7. Pause → Value "2" recorded                              │
│                           ↓                                 │
│  8. Repeat for remaining fields                             │
│                           ↓                                 │
│  9. Final haptic → Auto-close (no "success" screen)         │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Visual Feedback (Minimal)

During input, the user sees only what's necessary:

```
┌───────────────────────┐
│       ENERGY          │  ← Field name (could be icon)
│                       │
│ ━━━━━━━━━━━━━━━━━━━━  │  ← Timeout bar (shrinks)
│                       │
│          3            │  ← Tap count (grows with each tap)
│                       │
│       ● ● ● ○         │  ← Visual dots (optional)
│                       │
└───────────────────────┘
```

Design principles:
- No colors conveying judgment (no red=bad, green=good)
- No motivational messages
- No streaks, badges, or gamification
- Number and timeout bar only
- Haptic is primary feedback, visual is secondary

### The Pause Mechanism

```
Tap → Reset 1-second timer
Tap → Reset 1-second timer
Tap → Reset 1-second timer
... no tap for 1 second ...
Timer fires → Record value → Haptic pulse → Next field
```

This allows rapid tapping without accidentally advancing, while still being fast. The pause duration is tunable (0.8s - 1.2s based on testing).

### Tap-to-Binary Conversion

What you've built is a **unary-to-binary converter** for human state:

```
Human Input (unary):   tap tap tap  →  3 (decimal)  →  11 (binary)
                       │││
                       └└└── physical count = encoded value

No abstraction layer. No translation. No cognitive load.
```

---

## Data Encoding: The Bit-Level Design

### Core Encoding Scheme

Each field is stored as 2 bits (values 0-3):

```
00 = 0 = None/Bad/Lowest
01 = 1 = Low/Poor
10 = 2 = Medium/Okay
11 = 3 = High/Great/Highest
```

A single log entry with 4 fields = 8 bits = 1 byte:

```
[Energy: 2 bits][Mood: 2 bits][Stress: 2 bits][Focus: 2 bits]

Example: Energy=3, Mood=2, Stress=1, Focus=3
         11        10       01        11

Stored as: 11100111 = 0xE7 = 231

Full entry: [4-byte timestamp][1-byte data] = 5 bytes
```

### Bit-Width Options for Different Data Types

Not all fields need 2 bits. Match precision to the data:

| Bits | States | Best For | Examples |
|------|--------|----------|----------|
| 1 | 2 | Binary events | Exercised?, Caffeine?, Alcohol?, Outside?, Meditated? |
| 2 | 4 | Subjective gradients | Energy, Mood, Stress, Focus, Sleep quality |
| 3 | 8 | Finer gradients | Probably overkill—measures noise, not signal |

### Hybrid Encoding: More Fields, Same Space

By mixing 1-bit and 2-bit fields, you can capture more dimensions in a single byte:

```
Option A: 4 gradient fields (current design)
[energy 2b][mood 2b][stress 2b][focus 2b] = 8 bits, 4 fields

Option B: Mixed behavioral + state data
[caffeine 1b][exercise 1b][outside 1b][social 1b][energy 2b][mood 2b] = 8 bits, 6 fields

Option C: Dense behavioral tracking
[caffeine][exercise][alcohol][outside][social][meditated][screens][slept_well] = 8 bits, 8 binary fields
```

**Option B is powerful** because it captures both:
- **Inputs** (what you did): caffeine, exercise, outside, social
- **Outputs** (how you feel): energy, mood

This enables causal analysis: "When I have caffeine AND exercise, my mood is 0.7 points higher on average."

### Multi-Byte Schemas

For richer tracking, use multiple bytes with context-aware logging:

```
MORNING LOG (1 byte):
[sleep_quality 2b][dreams 1b][rested 1b][caffeine 1b][exercise_planned 1b][energy 2b]

AFTERNOON LOG (1 byte):
[exercised 1b][outside 1b][social 1b][productive 1b][energy 2b][mood 2b]

EVENING LOG (1 byte):
[alcohol 1b][screens_late 1b][stress 2b][mood 2b][day_rating 2b]

Total: 3 bytes per day = 1,095 bytes per year ≈ 1 KB/year
```

### Storage Efficiency

```
Conservative estimate:
- Entries per day: 3 (morning, afternoon, evening)
- Bytes per entry: 5 (4-byte Unix timestamp + 1-byte data)
- Bytes per year: 3 × 365 × 5 = 5,475 bytes ≈ 5.3 KB

Aggressive estimate (hourly for 16 waking hours):
- Entries per day: 16
- Bytes per year: 16 × 365 × 5 = 29,200 bytes ≈ 28.5 KB

A decade of hourly tracking < 300 KB
A lifetime of 3x daily tracking < 500 KB

You could store your entire emotional history in less space than a single photo.
```

### Why Compact Encoding Matters

Beyond storage savings:

1. **Fast parsing:** Bitwise operations, no string parsing
2. **Pattern analysis:** Correlation math on integers
3. **Export friendly:** Simple binary or CSV format
4. **Portable:** Fits in a QR code, text message, or URL parameter
5. **Private:** Raw bytes are meaningless without schema

---

## State-Space: A New Way to See Your Life

### You Exist in State-Space

With 4 two-bit fields, you have 256 possible states (2^8). Think of this as a **256-point state-space** that contains all possible "you" configurations:

```
Simplified 2D view (Energy × Mood):

         Energy
            ▲
        3   │   ·  ·  ·  ·      Each dot = possible state
        2   │   ·  ·  ★  ·      ★ = You right now (Energy=2, Mood=3)
        1   │   ·  ·  ·  ·
        0   │   ·  ·  ·  ·
            └──────────────▶
                0  1  2  3  Mood
```

In reality, you have 4 dimensions (or more), but the principle holds.

### Your Life is a Trajectory

Each log entry is a point. Over time, you trace a path through state-space:

```
Day 1: (3,3,1,2) → Day 2: (2,2,2,2) → Day 3: (1,1,3,1) → Day 4: (2,3,1,2)
       ↑                  ↑                  ↑                  ↑
    high energy       medium            crashed            recovering
    great mood          meh             stressed           bouncing back
```

**Patterns are trajectories that repeat.** A "crash" isn't a single point—it's a recognizable path through state-space that you've traveled before.

### What Analysis Reveals

With enough data, you can answer:
- What states do you visit most often? (Your "home base")
- What transitions are common? (State A → State B)
- What states do you never visit? (Impossible combinations for you)
- What's your state-space "orbit"? (Typical weekly/monthly cycle)

---

## Fractal Time Patterns

### The Core Insight

Human experience has **self-similar patterns across time scales**. The crash you feel at 3pm Tuesday might be a fractal echo of the crash you feel every Thursday, which echoes the crash you feel at end of each month, which echoes the burnout you feel every winter.

```
FRACTAL STRUCTURE OF HUMAN STATE:

Year level:     ╭──────────────────────────────────────╮
                │  Seasonal patterns                   │
                │  Winter depression? Summer peaks?    │
                ╰──────────────────────────────────────╯
                           contains patterns that echo in...

Month level:        ╭──────────────────────────────╮
                    │  Monthly cycles              │
                    │  Hormonal? Work sprints?     │
                    │  Start-of-month energy?      │
                    ╰──────────────────────────────╯
                           contains patterns that echo in...

Week level:             ╭────────────────────────╮
                        │  Weekly rhythm         │
                        │  Monday dread?         │
                        │  Wednesday peak?       │
                        │  Friday relief?        │
                        ╰────────────────────────╯
                           contains patterns that echo in...

Day level:                  ╭──────────────────╮
                            │  Daily rhythm    │
                            │  Morning person? │
                            │  Afternoon dip?  │
                            │  Second wind?    │
                            ╰──────────────────╯
                               contains patterns that echo in...

Hour level:                     ╭────────────╮
                                │  Ultradian │
                                │  ~90 min   │
                                │  cycles    │
                                ╰────────────╯
```

### Finding Echoes Across Scales

The goal is to discover patterns that **rhyme** across time scales:

```
EXAMPLE: Discovered "Surge-Crash" Pattern

Hour scale (within 90-min work block):
  First 45min:  ███████ (high focus)
  Last 45min:   ██ (depleted)

Day scale (within single day):
  Morning:      ███████ (peak energy)
  Afternoon:    ████ (declining)
  Evening:      ██ (crashed)

Week scale:
  Mon-Wed:      ███████ (high output)
  Thu:          ████ (declining)
  Fri-Sun:      ██ (recovery)

Month scale:
  Week 1-2:     ███████ (fresh from rest)
  Week 3:       ████ (grinding)
  Week 4:       ██ (need a break)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

INSIGHT: You have a consistent surge-crash rhythm
         operating at multiple time scales simultaneously.

         This isn't random variance. This is your signature.

         Interventions should target the PATTERN, not individual crashes.
```

### Data Structure for Multi-Scale Analysis

```
Raw data (finest grain captured):
[timestamp, byte] [timestamp, byte] [timestamp, byte] ...

Computed aggregations:
├── Hour averages     (if tracking that fine)
├── Day averages      (mean of 3 entries)
├── Week averages     (mean of 7 days)
├── Month averages    (mean of ~30 days)
├── Quarter averages  (mean of 3 months)
└── Year averages     (mean of 12 months)

Each scale enables different pattern detection:
- Hour:   Ultradian rhythms, work/break cycles
- Day:    Circadian patterns, morning vs. evening person
- Week:   Social rhythms, workday vs. weekend
- Month:  Hormonal cycles, project sprints, billing cycles
- Year:   Seasonal affective patterns, annual stress points
```

### Pattern Detection Approaches

```python
# Pseudocode for fractal pattern analysis

def detect_repeating_pattern(timeseries, min_length=3, max_length=14):
    """Find sequences that repeat in the data"""
    patterns = []
    for length in range(min_length, max_length):
        for start in range(len(timeseries) - length * 2):
            pattern = timeseries[start:start + length]
            # Search for similar sequences elsewhere
            matches = find_similar_sequences(timeseries, pattern, threshold=0.8)
            if len(matches) >= 3:  # Pattern appears 3+ times
                patterns.append({
                    'sequence': pattern,
                    'occurrences': matches,
                    'period': detect_period(matches)
                })
    return patterns

def find_cross_scale_echoes(data):
    """Find patterns that appear at multiple time scales"""
    scales = ['hour', 'day', 'week', 'month']
    patterns_by_scale = {s: detect_patterns_at_scale(data, s) for s in scales}

    echoes = []
    for i, scale1 in enumerate(scales):
        for scale2 in scales[i+1:]:
            for p1 in patterns_by_scale[scale1]:
                for p2 in patterns_by_scale[scale2]:
                    similarity = shape_similarity(normalize(p1), normalize(p2))
                    if similarity > 0.75:
                        echoes.append({
                            'small_scale': scale1,
                            'large_scale': scale2,
                            'pattern_shape': describe_shape(p1),
                            'similarity': similarity
                        })
    return echoes
```

---

## Default Fields (Customizable)

### Recommended Starting Set

| Field | Question | Scale | Bits |
|-------|----------|-------|------|
| Energy | How's your energy? | 0=Exhausted, 1=Low, 2=Good, 3=High | 2 |
| Mood | How's your mood? | 0=Bad, 1=Meh, 2=Good, 3=Great | 2 |
| Stress | Stress level? | 0=None, 1=Low, 2=Medium, 3=High | 2 |
| Focus | How focused? | 0=Scattered, 1=Distracted, 2=Okay, 3=Locked in | 2 |

This captures the essential state vector in 1 byte.

### Extension Fields (Add Based on Goals)

**Behavioral inputs (1 bit each):**
- Caffeine today?
- Exercised?
- Went outside?
- Social interaction?
- Meditated?
- Alcohol yesterday?
- Good sleep?

**State outputs (2 bits each):**
- Sleep quality (morning log)
- Anxiety level
- Physical pain
- Motivation
- Creativity
- Patience

**The key insight:** Track inputs (behaviors) AND outputs (states) to enable causal analysis.

---

## Going Lower: Sub-Day Tracking Without Friction

If you want hourly or finer resolution without hourly effort:

### Option A: Event-Triggered Micro-Logs

Not scheduled, but triggered by natural transitions:

```
- Just woke up → quick log (sleep quality, energy)
- Just finished eating → optional log
- Finished work block → quick log (focus, energy)
- About to sleep → quick log (day rating, stress)

Result: 4-8 natural log points per day
        Captures transitions, not arbitrary clock times
```

### Option B: Passive State Persistence

```
Assumption: State persists until updated

Watch complication shows LAST logged state
When you glance and it feels wrong → tap to update
Otherwise → assume state continues

Result: Sparse explicit updates, implicit continuous signal
        You only log CHANGES, not confirmations
```

### Option C: Single-Field Rotation

For maximum frequency with minimum friction:

```
Every N hours (or on wrist-raise), ask ONE field only:

10:00 - "Energy?" → tap tap → done (2 seconds)
11:30 - "Mood?" → tap tap tap → done
13:00 - "Focus?" → tap → done
...

Rotates through fields
Never asks more than 1 at a time
Full state vector reconstructed from rolling window
```

### Option D: Binary-Only Quick Capture

Reduce to pure 1-bit fields for maximum speed:

```
"Better or worse than last log?"

Tap once = worse/lower
Tap twice = same
Tap three times = better/higher

One gesture = full update
Delta encoding from previous state
```

---

## Analysis Goals

### Correlations to Discover

```
Behavioral → State:
├── Does exercise correlate with next-day mood?
├── Does caffeine correlate with focus (and afternoon crash)?
├── Does alcohol correlate with next-morning energy?
├── Does social time correlate with mood?
└── Does outdoor time correlate with stress reduction?

State → State:
├── Does stress predict poor sleep?
├── Does low energy predict low mood (or vice versa)?
├── Does high focus drain into low energy?
└── What's the lag between trigger and effect?
```

### Cycles to Identify

```
Daily:    Morning person vs. night owl?
          Energy peaks and troughs?
          Focus windows?

Weekly:   Monday dread real?
          Mid-week peak?
          Weekend recovery pattern?

Monthly:  Hormonal cycles?
          Work sprint/crash cycles?
          Monthly billing/deadline stress?

Yearly:   Seasonal affective patterns?
          Holiday stress?
          Summer highs?
```

### Triggers and Sequences

```
Predictive patterns:
├── What 3-day sequence predicts a crash?
├── What conditions precede your best days?
├── Early warning signs for stress spirals?
└── Recovery patterns after bad periods?

Example discovery:
"When you have [low sleep + caffeine + no exercise] for 2 days,
 there's a 78% chance day 3 is a crash (mood ≤ 1)"
```

### Personal Baselines

```
What's YOUR normal?
├── Average energy by time of day
├── Mood variance (are you stable or variable?)
├── Stress baseline (chronically stressed or generally calm?)
├── Focus distribution (often scattered or usually locked in?)

Deviation detection:
├── "Your energy today is 1.5 std dev below your average"
├── "You've been declining for 4 days—unusual for you"
└── "This is your 3rd high-stress week in a row"
```

---

## Platform Strategy

### Phase 1: Desktop Prototype

Test the core UX with mouse clicks:

```
Goals:
├── Validate tap-counting feels intuitive
├── Tune timeout duration (0.8s? 1.0s? 1.2s?)
├── Test field ordering
├── Verify binary encoding/decoding
└── Generate test data for analysis scripts

Implementation:
├── Python/Tkinter or simple web page
├── Click anywhere = tap
├── Keyboard number = direct entry (testing only)
├── Log to CSV file
└── Basic playback/review
```

### Phase 2: Apple Watch App

The ideal platform for real usage:

```
Why Watch:
├── Always on wrist (no phone fumbling)
├── Complication for instant launch
├── Haptic feedback for eyes-free use
├── Small screen enforces simplicity
├── No other apps to distract
└── Sync to iPhone/iCloud automatic

Technical:
├── watchOS 9+ / SwiftUI
├── WatchConnectivity for phone sync
├── CloudKit for backup
├── HealthKit integration (optional)
└── Background refresh for reminders
```

### Phase 3: Analysis Dashboard

Visualize and explore collected data:

```
Core visualizations:
├── Time series plots (zoomable: hour → year)
├── Calendar heatmaps (like GitHub contributions)
├── Correlation matrices (what predicts what?)
├── Distribution histograms (where do you live in state-space?)
├── Fractal pattern overlays (echoes across scales)
└── Predictive alerts ("pattern suggests crash coming")

Implementation:
├── Python + Plotly for exploration
├── Web dashboard for daily use
└── Export to CSV/JSON for external tools
```

---

## Technical Architecture

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│   Apple Watch   │────▶│   iPhone App    │────▶│  Cloud/Local    │
│   (Capture)     │     │  (Sync + View)  │     │  (Storage)      │
│                 │     │                 │     │                 │
│  - Tap input    │     │  - Data merge   │     │  - CloudKit or  │
│  - Haptic FB    │     │  - Basic stats  │     │    local SQLite │
│  - Encode byte  │     │  - Export       │     │  - Backup       │
└─────────────────┘     └─────────────────┘     └─────────────────┘
                                                        │
                                                        ▼
                                               ┌─────────────────┐
                                               │ Analysis Engine │
                                               │ (Python/Local)  │
                                               │                 │
                                               │  - Correlations │
                                               │  - Patterns     │
                                               │  - Predictions  │
                                               └─────────────────┘
                                                        │
                                                        ▼
                                               ┌─────────────────┐
                                               │   Dashboard     │
                                               │ (Web/Local)     │
                                               │                 │
                                               │  - Heatmaps     │
                                               │  - Trends       │
                                               │  - Fractals     │
                                               └─────────────────┘
```

### Data Flow

1. **Capture:** Watch app receives taps → encodes to byte → adds timestamp
2. **HealthKit pull:** Grab physiological snapshot (steps, HR, HRV, etc.)
3. **Bundle:** Combine subjective (taps) + objective (HealthKit) into one entry
4. **Store locally:** Watch stores entries in local buffer
5. **Sync:** Watch → iPhone via WatchConnectivity (or CloudKit direct)
6. **Persist:** iPhone stores in SQLite, syncs to CloudKit
7. **Export:** On-demand CSV/JSON export for analysis
8. **Analyze:** Python scripts process export for patterns
9. **Visualize:** Dashboard renders insights

---

## HealthKit Integration: Passive Physiological Context

### The Idea

Every tap session automatically captures a **physiological snapshot** from HealthKit. Zero extra effort from user. You get:

```
┌─────────────────────────────────────────────────────────────────────┐
│                                                                     │
│  SUBJECTIVE (your taps)          OBJECTIVE (HealthKit, automatic)   │
│  ─────────────────────           ─────────────────────────────────  │
│                                                                     │
│  Energy: 3                       Steps (last hour): 847             │
│  Mood: 2                         Heart rate: 72 bpm                 │
│  Stress: 1                       HRV (SDNN): 42 ms                  │
│  Focus: 3                        Distance: 0.6 km                   │
│                                  Active calories: 89                │
│                                  Sleep (last night): 6.2 hrs        │
│                                                                     │
│  = 1 byte                        = ~12-20 bytes                     │
│                                                                     │
│  BUNDLED INTO ONE ENTRY                                             │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Why This Matters

**Validation:** Does your subjective "low energy" correlate with objective poor sleep?

**Hidden patterns:** Your HRV drops before you consciously feel stressed.

**Predictive power:** "When HRV < 35ms AND sleep < 6hrs, there's 80% chance you'll log mood ≤ 1 tomorrow."

**Causation hunting:** Which came first - the low mood or the missed workout?

### Available HealthKit Data Types

| Category | Data Type | API Identifier | Notes |
|----------|-----------|----------------|-------|
| **Activity** | Steps | `stepCount` | Cumulative or since last log |
| | Distance | `distanceWalkingRunning` | Kilometers/miles |
| | Active calories | `activeEnergyBurned` | kcal |
| | Exercise minutes | `appleExerciseTime` | From workouts |
| | Stand hours | `appleStandHour` | 0-24 |
| **Heart** | Heart rate | `heartRate` | Current or average |
| | Resting HR | `restingHeartRate` | Daily metric |
| | HRV | `heartRateVariabilitySDNN` | Stress/recovery indicator |
| | Walking HR avg | `walkingHeartRateAverage` | Fitness indicator |
| **Sleep** | Sleep analysis | `sleepAnalysis` | Duration + stages (iOS 16+) |
| | Time in bed | Derived | From sleep data |
| **Other** | Blood oxygen | `oxygenSaturation` | If available |
| | Respiratory rate | `respiratoryRate` | Breaths/min |
| | Noise exposure | `environmentalAudioExposure` | dB average |

### Data Capture Strategy

**On each log session, query:**

```swift
// Pseudocode for HealthKit snapshot

func captureHealthSnapshot() -> HealthData {
    let now = Date()
    let hourAgo = now.addingTimeInterval(-3600)
    let lastLog = getLastLogTimestamp()

    return HealthData(
        // Activity (since last log or last hour, whichever is shorter)
        steps: querySum(.stepCount, from: lastLog ?? hourAgo, to: now),
        distance: querySum(.distanceWalkingRunning, from: lastLog ?? hourAgo, to: now),
        activeCalories: querySum(.activeEnergyBurned, from: lastLog ?? hourAgo, to: now),

        // Heart (most recent sample)
        heartRate: queryMostRecent(.heartRate),
        hrv: queryMostRecent(.heartRateVariabilitySDNN),
        restingHR: queryToday(.restingHeartRate),

        // Sleep (last night)
        sleepHours: querySleepDuration(lastNight: true),

        // Computed
        timeSinceLastLog: now.timeIntervalSince(lastLog ?? now)
    )
}
```

### Encoding Options

**Option A: Separate storage**
```
Subjective: [timestamp][1 byte state]
Objective:  [timestamp][variable health blob]

Linked by timestamp.
```

**Option B: Unified entry (recommended)**
```
[4-byte timestamp][1-byte state][N-byte health data]

Health data structure:
├── steps (2 bytes, 0-65535)
├── heart_rate (1 byte, 40-200 → 0-160)
├── hrv (1 byte, 0-255 ms)
├── sleep_minutes (2 bytes, 0-1440)
├── active_cal (2 bytes, 0-65535)
├── distance_meters (2 bytes, 0-65535)
└── flags (1 byte: has_workout, outdoors, etc.)

Total: 4 + 1 + 12 = 17 bytes per entry
Still tiny: 17 × 3 × 365 = 18.6 KB/year
```

**Option C: Compressed deltas**
```
Store full snapshot on first log of day.
Subsequent logs store only deltas from morning baseline.
Even smaller.
```

### Query Windows

| Data Type | Query Window | Rationale |
|-----------|--------------|-----------|
| Steps | Since last log | Captures activity between logs |
| Distance | Since last log | Same |
| Heart rate | Last 5 min average | Smooths out noise |
| HRV | Most recent | Usually updated every few hours |
| Resting HR | Today's value | Daily metric |
| Sleep | Last night | Fixed window |
| Active calories | Since last log | Activity between logs |

### Privacy Considerations

- All data stays on device (or user's iCloud)
- HealthKit requires explicit permission per data type
- User can enable/disable specific metrics
- Export excludes health data by default (opt-in)

### Correlation Analysis Possibilities

With combined subjective + objective data:

```
DISCOVERED CORRELATIONS:

Strong:
├── Sleep < 6hrs → Energy rating 0.9 lower (p < 0.01)
├── HRV < 35ms → Stress rating 0.7 higher (p < 0.01)
├── Steps > 8000 → Mood rating 0.5 higher (p < 0.05)
└── No exercise 2+ days → Focus rating 0.6 lower (p < 0.05)

Predictive:
├── HRV dropping + sleep < 6hrs = 78% chance of crash tomorrow
├── Morning HR > 10bpm above baseline = stress day incoming
└── 3 days low steps + low sleep = mood spiral likely

Personal discoveries:
├── YOUR threshold for sleep: 6.5 hrs (below = noticeable drop)
├── YOUR HRV baseline: 48ms (below = stressed, above = recovered)
├── YOUR step sweet spot: 6000-10000 (more ≠ better for you)
```

### Implementation Phases

**Phase 1: Basic capture**
- Steps, distance, heart rate, sleep duration
- Store alongside subjective data
- Simple correlation charts

**Phase 2: Advanced metrics**
- HRV, resting HR, respiratory rate
- Time-lagged correlations (yesterday's X → today's Y)
- Anomaly detection

**Phase 3: Predictive**
- Train personal models on your data
- "Based on your patterns, tomorrow might be rough"
- Intervention suggestions

### watchOS Code Sketch

```swift
import HealthKit

class HealthCapture {
    let healthStore = HKHealthStore()

    // Types we want to read
    let readTypes: Set<HKObjectType> = [
        HKQuantityType(.stepCount),
        HKQuantityType(.distanceWalkingRunning),
        HKQuantityType(.heartRate),
        HKQuantityType(.heartRateVariabilitySDNN),
        HKQuantityType(.restingHeartRate),
        HKQuantityType(.activeEnergyBurned),
        HKCategoryType(.sleepAnalysis)
    ]

    func requestAuthorization() async throws {
        try await healthStore.requestAuthorization(
            toShare: [],  // We don't write, only read
            read: readTypes
        )
    }

    func captureSnapshot() async -> HealthSnapshot {
        async let steps = queryStepsSinceLastLog()
        async let hr = queryRecentHeartRate()
        async let hrv = queryRecentHRV()
        async let sleep = queryLastNightSleep()

        return HealthSnapshot(
            steps: await steps,
            heartRate: await hr,
            hrv: await hrv,
            sleepMinutes: await sleep
        )
    }

    private func queryStepsSinceLastLog() async -> Int {
        // Implementation: HKStatisticsQuery with sum
    }

    private func queryRecentHeartRate() async -> Int {
        // Implementation: HKSampleQuery, most recent
    }

    // ... etc
}
```

### Entry Structure with Health Data

```swift
struct LogEntry: Codable {
    let timestamp: Date

    // Subjective (1 byte encoded)
    let energy: Int      // 0-3
    let mood: Int        // 0-3
    let stress: Int      // 0-3
    let focus: Int       // 0-3

    // Objective (from HealthKit)
    let steps: Int?
    let heartRate: Int?
    let hrv: Int?
    let sleepMinutes: Int?
    let activeCalories: Int?
    let distanceMeters: Int?

    // Computed
    var encodedState: UInt8 {
        UInt8((energy << 6) | (mood << 4) | (stress << 2) | focus)
    }
}
```

### CSV Export with Health Data

```csv
timestamp,state,energy,mood,stress,focus,steps,hr,hrv,sleep_min,active_cal,distance_m
2025-12-06T10:30:00,231,3,2,1,3,847,72,42,372,89,620
2025-12-06T14:00:00,170,2,2,2,2,2341,68,45,,156,1890
2025-12-06T18:30:00,117,1,1,3,1,4502,78,38,,201,3400
```

---

## File Format Options

### Option A: Human-Readable CSV

```csv
timestamp,energy,mood,stress,focus
2025-12-06T10:30:00,3,2,1,3
2025-12-06T14:00:00,2,2,2,2
2025-12-06T18:30:00,1,1,3,1
```

Pros: Easy debugging, works with any tool
Cons: Larger storage, slower parsing

### Option B: Compact CSV with Encoded Byte

```csv
timestamp,data
2025-12-06T10:30:00,231
2025-12-06T14:00:00,170
2025-12-06T18:30:00,117
```

Pros: Compact, fast parsing, easy to decode
Cons: Requires schema knowledge to interpret

### Option C: Pure Binary

```
[4-byte unix timestamp][1-byte data][4-byte unix timestamp][1-byte data]...
```

Pros: Minimal storage, fastest parsing
Cons: Not human-readable, needs tools to inspect

### Option D: JSON Lines

```json
{"t":1733484600,"d":231}
{"t":1733497200,"d":170}
{"t":1733513400,"d":117}
```

Pros: Self-describing, easy to parse, appendable
Cons: Larger than binary

**Recommendation:** Start with Option B (compact CSV) for debugging, migrate to binary for production if needed.

---

## Scientific Instrument vs. Consumer App

This table clarifies the design philosophy:

| Traditional Tracker | Human Patterns |
|---------------------|----------------|
| Wants your attention | Wants your data |
| Optimizes for engagement | Optimizes for signal fidelity |
| Measures "you + app experience" | Measures "you" |
| Adds cognitive load | Removes cognitive load |
| You adapt to the app | The app adapts to you |
| Gamification, streaks, rewards | None—data is the reward |
| Pretty UI, animations | Minimal UI, haptics |
| Encourages long sessions | Encourages 5-second sessions |
| Social features, sharing | Private by default |
| Subscription business model | You own your data |

---

## Testing Approach

### Desktop Prototype Spec

**Input:**
- Mouse clicks = taps
- Keyboard 0-3 = quick override (testing only)
- Escape = cancel/restart

**Display:**
- Current field name (large)
- Tap count (very large)
- Timeout bar (visual countdown)
- Logged values summary (after completion)

**Output:**
- CSV file with timestamps and values
- Console log of all events for debugging

**Test Scenarios:**

| Test | What to Validate |
|------|------------------|
| Normal flow | Tap-pause-tap-pause through all fields works |
| Rapid taps | Counting is accurate at high speed |
| Long pause | Timeout triggers correctly |
| Zero taps | Handled gracefully (skip or record 0?) |
| Many taps | Capped at max value (3) |
| Cancel mid-flow | Can restart cleanly |
| Timeout tuning | Find the sweet spot (0.8-1.2s) |

---

## Open Questions

### Input Design
1. Should 0 taps be valid, or minimum 1 tap?
2. How to handle "skip this field" gesture? (Long press? Swipe?)
3. Should taps beyond max (3) be ignored or wrap?
4. Is 1 second the right timeout, or should it adapt to user speed?

### Data Design
5. What's the ideal number of fields? (4 seems right, but test)
6. Should values be 0-3 (4 levels) or 1-4 (more intuitive)?
7. Mix 1-bit and 2-bit fields, or keep uniform?
8. Store raw entries only, or pre-compute aggregates?

### Behavioral
9. Notification frequency for logging reminders?
10. How to maintain semantic consistency? ("3 energy" = same thing over time)
11. How to handle timezone changes and travel?
12. What's the minimum data for useful patterns? (2 weeks? 1 month?)

### Privacy
13. Local-only or cloud sync?
14. Encryption at rest?
15. Export formats for portability?

---

## Why This Could Work

1. **Speed:** 5-8 seconds vs. 30+ seconds for typical trackers
2. **Signal preservation:** Minimal UI = minimal contamination
3. **Cognitive match:** 4-point scale matches human resolution
4. **Physical intuition:** Tap count = value, no abstraction
5. **Eyes-free capable:** Haptics enable blind operation
6. **Consistency:** Low friction = higher adherence
7. **Rich data:** Multiple dimensions captured per entry
8. **Analysis ready:** Binary encoding = fast pattern detection
9. **Fractal insight:** Same data enables hour→year analysis
10. **Privacy first:** Local-first, you own your data

---

## Inspiration / Prior Art

- **Daylio:** Mood tracker (proves demand, but too many taps)
- **Bearable:** Health tracker (comprehensive but slow)
- **One Sec:** Uses friction as feature (different goal, interesting)
- **Tally counters:** Physical click counters (our input inspiration)
- **Morse code:** Information density in simple signals
- **Quantified Self movement:** The data is valuable
- **Heart rate variability:** Physiological signal analysis techniques
- **Technical analysis:** Pattern recognition in time series

---

## Next Steps

- [ ] Build desktop prototype to validate tap-counting UX
- [ ] Tune timeout duration through testing
- [ ] Validate 4-field default set (or adjust)
- [ ] Test with real daily usage for 2+ weeks
- [ ] Build basic analysis scripts (reuse Plotly viz patterns)
- [ ] Decide on field schema (pure 2-bit vs. hybrid)
- [ ] If prototype validates → build watchOS app
- [ ] Design notification/reminder system
- [ ] Create cross-scale pattern detection algorithms
- [ ] Build dashboard for visualizing fractals

---

*Document created: 2025-12-06*
*Last updated: 2025-12-06*
*Status: Deep concept + planning*
*Next: Desktop prototype for UX validation*
