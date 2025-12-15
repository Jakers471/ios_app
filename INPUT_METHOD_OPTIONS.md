# Input Method Options

Evaluating alternatives to tap-counting for Human Patterns.

---

## Current: Tap Counting

```
Tap tap tap → pause → value recorded → next field
```

| Aspect | Assessment |
|--------|------------|
| Speed | ~6s (4 fields × 1.5s) |
| Eyes-free | ✓ Yes (haptic feedback) |
| Cognitive load | Very low (count = value) |
| Signal contamination | Minimal |
| Error rate | Medium (miscounts possible) |

---

## Option A: Bubble Grid UI

```
┌───┬───┐
│ 0 │ 1 │  tap value directly
├───┼───┤
│ 2 │ 3 │
└───┴───┘
```

| Aspect | Assessment |
|--------|------------|
| Speed | ~3-4s |
| Eyes-free | ✗ No (requires looking) |
| Cognitive load | Low |
| Signal contamination | **High** (visual parsing) |
| Error rate | Low |

**Verdict:** Faster but defeats core purpose. Becomes Daylio.

---

## Option B: Scribble/Symbol Drawing

```
Draw symbol → recognized → full log recorded → screen clears
```

Could configure symbols to mean specific states or full entries.

| Aspect | Assessment |
|--------|------------|
| Speed | ~3-4s (if recognition works) |
| Eyes-free | Partial |
| Cognitive load | Medium (symbol vocabulary) |
| Signal contamination | Medium |
| Error rate | High (recognition errors) |

**Verdict:** Elegant concept but fragile. watchOS scribble is finicky.

---

## Option C: Two-Finger Gestures

```
1 finger tap = 1
2 finger tap = 2
3 finger tap = 3
```

| Aspect | Assessment |
|--------|------------|
| Speed | ~5s |
| Eyes-free | ✓ Yes |
| Cognitive load | Low |
| Signal contamination | Minimal |
| Error rate | Medium-high (small screen) |

**Verdict:** Cramped on 40mm watch. Touch detection unreliable.

---

## Option D: Digital Crown Selection

```
Raise wrist → field shown
Rotate crown: 0...1...2...3 (haptic detents)
Click crown → confirm, next field
```

| Aspect | Assessment |
|--------|------------|
| Speed | ~4-5s |
| Eyes-free | ✓ Yes (haptic detents) |
| Cognitive load | Very low |
| Signal contamination | Minimal |
| Error rate | Low |

**Verdict:** Promising. Rotation feels analog/intuitive. Preserves eyes-free.

---

## Option E: Position-Aware Single Tap

```
┌─────────────────┐
│     ENERGY      │
│  [1] [2] [3]    │  tap zone = value
└─────────────────┘
```

| Aspect | Assessment |
|--------|------------|
| Speed | ~3s (4 taps total) |
| Eyes-free | ✗ No (must see zones) |
| Cognitive load | Very low |
| Signal contamination | Low-medium |
| Error rate | Low |

**Verdict:** Good compromise if okay with brief glance.

---

## Option F: Gesture Shortcuts

```
Swipe right = "average day" (2,2,2,2)
Swipe up = "great day" (3,3,1,3)
Swipe down = "rough day" (1,1,3,1)
Tap = custom entry (full flow)
```

| Aspect | Assessment |
|--------|------------|
| Speed | ~2s for common states |
| Eyes-free | ✓ Yes |
| Cognitive load | Low (3-4 gestures to learn) |
| Signal contamination | Minimal |
| Error rate | Low |

**Verdict:** Excellent for stable patterns. Falls back to taps for variance.

---

## Option G: Delta Encoding

```
"Better, same, or worse than last log?"

Tap once = worse/lower
Tap twice = same
Tap three times = better/higher
```

| Aspect | Assessment |
|--------|------------|
| Speed | ~3s (one gesture per field) |
| Eyes-free | ✓ Yes |
| Cognitive load | Low |
| Signal contamination | Minimal |
| Error rate | Low |

**Verdict:** Fast for gradual changes. Needs baseline reference.

---

## Hybrid Approaches

### Crown + Tap
- Crown rotation for value selection
- Screen tap to confirm and advance
- Combines analog feel with quick confirmation

### Gestures + Tap Fallback
- Swipe gestures for preset states (80% of logs)
- Tap counting for custom values (20% of logs)
- Optimizes common case without losing flexibility

### Position Tap + Haptic
- Tap zones for value (requires one glance)
- Strong haptic confirms selection
- Fastest explicit selection method

---

## Decision Factors

1. **How variable is your state day-to-day?**
   - High variance → tap counting or crown
   - Low variance → gesture shortcuts

2. **Is eyes-free critical?**
   - Yes → crown, tap counting, gestures
   - No → bubble UI, position taps

3. **Tolerance for errors?**
   - Low → bubble UI, position taps
   - High → scribble, two-finger

---

*Created: 2025-12-15*
