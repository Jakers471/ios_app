"""
Human Patterns: Tap-Based Life Logger - Desktop Prototype
==========================================================

Test the tap-counting UX before building the watchOS app.

CONTROLS:
  - Click anywhere or press SPACE = tap
  - Number keys 0-3 = quick-set value (for testing)
  - R = restart current session
  - Q = quit

TUNING:
  - Adjust TIMEOUT_MS below to find the sweet spot
"""

import tkinter as tk
from datetime import datetime
import csv
import os

# ============================================================
# CONFIGURATION - Tune these values!
# ============================================================

TIMEOUT_MS = 1000        # Time after last tap before value locks (milliseconds)
INITIAL_TIMEOUT_MS = 2500  # Time before first tap (allows 0 value)
MAX_VALUE = 3            # Maximum tap count (0-3 scale)
LOG_FILE = "human_patterns_log.csv"

# Colors (dark theme, Watch-like)
BG_COLOR = "#0a0a0f"
TEXT_COLOR = "#ffffff"
DIM_COLOR = "#555555"
ACCENT_COLOR = "#32d74b"  # Apple green
WARNING_COLOR = "#ffd60a"  # Yellow
DANGER_COLOR = "#ff453a"   # Red

# ============================================================
# FIELD DEFINITIONS
# ============================================================

FIELDS = [
    {
        "name": "ENERGY",
        "question": "How's your energy?",
        "scale": ["Exhausted", "Low", "Good", "High"]
    },
    {
        "name": "MOOD",
        "question": "How's your mood?",
        "scale": ["Bad", "Meh", "Good", "Great"]
    },
    {
        "name": "STRESS",
        "question": "Stress level?",
        "scale": ["None", "Low", "Medium", "High"]
    },
    {
        "name": "FOCUS",
        "question": "How focused?",
        "scale": ["Scattered", "Distracted", "Okay", "Locked in"]
    },
]

# ============================================================
# MAIN APPLICATION
# ============================================================

class HumanPatternsApp:
    def __init__(self):
        self.current_field = 0
        self.tap_count = 0
        self.recorded_values = []
        self.timeout_id = None
        self.bar_animation_id = None
        self.time_remaining = 1.0
        self.is_first_tap = True
        self.session_active = True

        # Setup window
        self.root = tk.Tk()
        self.root.title("Human Patterns - Prototype")
        self.root.geometry("420x600")
        self.root.configure(bg=BG_COLOR)
        self.root.resizable(False, False)

        # Center window
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() - 420) // 2
        y = (self.root.winfo_screenheight() - 600) // 2
        self.root.geometry(f"420x600+{x}+{y}")

        # Bindings
        self.root.bind("<Button-1>", self.on_tap)
        self.root.bind("<space>", self.on_tap)
        self.root.bind("<Key>", self.on_key)

        # Build UI
        self.build_ui()

        # Start first field
        self.show_field()

    def build_ui(self):
        # Main container
        self.container = tk.Frame(self.root, bg=BG_COLOR)
        self.container.pack(expand=True, fill="both", padx=40, pady=40)

        # Progress indicator (shows which field we're on)
        self.progress_frame = tk.Frame(self.container, bg=BG_COLOR)
        self.progress_frame.pack(pady=(0, 30))

        self.progress_dots = []
        for i in range(len(FIELDS)):
            dot = tk.Label(
                self.progress_frame,
                text="●" if i == 0 else "○",
                font=("Helvetica", 12),
                fg=ACCENT_COLOR if i == 0 else DIM_COLOR,
                bg=BG_COLOR
            )
            dot.pack(side="left", padx=4)
            self.progress_dots.append(dot)

        # Field name
        self.field_label = tk.Label(
            self.container,
            text="",
            font=("Helvetica Neue", 28, "bold"),
            fg=TEXT_COLOR,
            bg=BG_COLOR
        )
        self.field_label.pack(pady=(0, 5))

        # Question
        self.question_label = tk.Label(
            self.container,
            text="",
            font=("Helvetica Neue", 13),
            fg=DIM_COLOR,
            bg=BG_COLOR
        )
        self.question_label.pack(pady=(0, 25))

        # Timeout bar container
        self.bar_container = tk.Frame(
            self.container,
            bg="#1c1c1e",
            height=6,
            width=300
        )
        self.bar_container.pack(pady=(0, 30))
        self.bar_container.pack_propagate(False)

        # Timeout bar (animated)
        self.timeout_bar = tk.Frame(
            self.bar_container,
            bg=ACCENT_COLOR,
            height=6
        )
        self.timeout_bar.place(x=0, y=0, width=300)

        # Tap count (big number)
        self.count_label = tk.Label(
            self.container,
            text="0",
            font=("Helvetica Neue", 140, "bold"),
            fg=TEXT_COLOR,
            bg=BG_COLOR
        )
        self.count_label.pack(pady=(0, 10))

        # Visual dots
        self.dots_frame = tk.Frame(self.container, bg=BG_COLOR)
        self.dots_frame.pack(pady=(0, 25))

        self.dots = []
        for i in range(MAX_VALUE + 1):
            dot = tk.Label(
                self.dots_frame,
                text="○",
                font=("Helvetica", 28),
                fg=DIM_COLOR,
                bg=BG_COLOR
            )
            dot.pack(side="left", padx=6)
            self.dots.append(dot)

        # Current value label (shows what the taps mean)
        self.value_label = tk.Label(
            self.container,
            text="",
            font=("Helvetica Neue", 16),
            fg=ACCENT_COLOR,
            bg=BG_COLOR
        )
        self.value_label.pack(pady=(0, 30))

        # Scale reference
        self.scale_label = tk.Label(
            self.container,
            text="",
            font=("Helvetica Neue", 10),
            fg=DIM_COLOR,
            bg=BG_COLOR
        )
        self.scale_label.pack(pady=(0, 0))

        # Instructions
        self.instruction_label = tk.Label(
            self.container,
            text="tap anywhere  •  space  •  0-3 keys",
            font=("Helvetica Neue", 10),
            fg="#333333",
            bg=BG_COLOR
        )
        self.instruction_label.pack(side="bottom", pady=(20, 0))

        # Timing info (for tuning)
        self.timing_label = tk.Label(
            self.container,
            text=f"timeout: {TIMEOUT_MS}ms",
            font=("Helvetica Neue", 9),
            fg="#222222",
            bg=BG_COLOR
        )
        self.timing_label.pack(side="bottom")

    def show_field(self):
        """Display the current field and start the timeout."""
        if self.current_field >= len(FIELDS):
            self.show_summary()
            return

        field = FIELDS[self.current_field]

        # Update progress dots
        for i, dot in enumerate(self.progress_dots):
            if i < self.current_field:
                dot.config(text="●", fg=ACCENT_COLOR)
            elif i == self.current_field:
                dot.config(text="●", fg=TEXT_COLOR)
            else:
                dot.config(text="○", fg=DIM_COLOR)

        # Update labels
        self.field_label.config(text=field["name"], fg=TEXT_COLOR)
        self.question_label.config(text=field["question"])

        # Scale hint
        scale = field["scale"]
        scale_text = f"0={scale[0]}   1={scale[1]}   2={scale[2]}   3={scale[3]}"
        self.scale_label.config(text=scale_text)

        # Reset state
        self.tap_count = 0
        self.is_first_tap = True
        self.time_remaining = 1.0
        self.session_active = True

        # Update display
        self.update_count_display()

        # Reset bar
        self.timeout_bar.place(x=0, y=0, width=300)
        self.timeout_bar.config(bg=ACCENT_COLOR)

        # Start initial timeout (longer, allows 0 value)
        self.start_timeout(INITIAL_TIMEOUT_MS)

    def on_tap(self, event=None):
        """Handle a tap (click or space)."""
        if not self.session_active:
            self.restart()
            return

        # Increment tap count (cap at MAX_VALUE)
        if self.tap_count < MAX_VALUE:
            self.tap_count += 1
            self.update_count_display()
        else:
            # Flash to show we're at max
            self.flash_max()

        # Reset timeout (uses shorter timeout after first tap)
        self.cancel_timers()
        self.time_remaining = 1.0
        self.is_first_tap = False
        self.start_timeout(TIMEOUT_MS)

    def on_key(self, event):
        """Handle keyboard input."""
        key = event.keysym.lower()

        # Quick number input (for testing)
        if key in ['0', '1', '2', '3'] and self.session_active:
            self.tap_count = int(key)
            self.update_count_display()
            self.cancel_timers()
            self.root.after(200, self.lock_value)

        # Restart
        elif key == 'r':
            self.restart()

        # Quit
        elif key == 'q':
            self.root.quit()

    def update_count_display(self):
        """Update the tap count and dots display."""
        self.count_label.config(text=str(self.tap_count))

        # Update dots
        for i, dot in enumerate(self.dots):
            if i < self.tap_count:
                dot.config(text="●", fg=ACCENT_COLOR)
            elif i == self.tap_count:
                dot.config(text="○", fg=TEXT_COLOR)
            else:
                dot.config(text="○", fg=DIM_COLOR)

        # Update value label
        if self.current_field < len(FIELDS):
            field = FIELDS[self.current_field]
            label = field["scale"][self.tap_count]
            self.value_label.config(text=label)

    def flash_max(self):
        """Visual feedback when at max value."""
        self.count_label.config(fg=WARNING_COLOR)
        self.root.after(100, lambda: self.count_label.config(fg=TEXT_COLOR))

    def start_timeout(self, duration_ms):
        """Start the timeout countdown with animated bar."""
        self.timeout_duration = duration_ms
        self.timeout_start = datetime.now()
        self.animate_bar()

    def animate_bar(self):
        """Animate the timeout bar shrinking."""
        elapsed = (datetime.now() - self.timeout_start).total_seconds() * 1000
        self.time_remaining = max(0, 1 - (elapsed / self.timeout_duration))

        if self.time_remaining <= 0:
            self.lock_value()
            return

        # Update bar width
        width = int(300 * self.time_remaining)
        self.timeout_bar.place(x=0, y=0, width=max(1, width))

        # Color based on time remaining
        if self.time_remaining > 0.5:
            self.timeout_bar.config(bg=ACCENT_COLOR)
        elif self.time_remaining > 0.25:
            self.timeout_bar.config(bg=WARNING_COLOR)
        else:
            self.timeout_bar.config(bg=DANGER_COLOR)

        # Continue animation
        self.bar_animation_id = self.root.after(16, self.animate_bar)  # ~60fps

    def cancel_timers(self):
        """Cancel any pending timers."""
        if self.timeout_id:
            self.root.after_cancel(self.timeout_id)
            self.timeout_id = None
        if self.bar_animation_id:
            self.root.after_cancel(self.bar_animation_id)
            self.bar_animation_id = None

    def lock_value(self):
        """Lock in the current value and advance to next field."""
        self.cancel_timers()
        self.recorded_values.append(self.tap_count)

        # Visual confirmation
        self.field_label.config(fg=ACCENT_COLOR)
        self.timeout_bar.place(x=0, y=0, width=0)

        # Advance to next field after brief pause
        self.current_field += 1
        self.root.after(400, self.show_field)

    def show_summary(self):
        """Show the logged values and save to CSV."""
        self.session_active = False

        # Update progress dots
        for dot in self.progress_dots:
            dot.config(text="●", fg=ACCENT_COLOR)

        # Clear/update display
        self.field_label.config(text="LOGGED", fg=ACCENT_COLOR)
        self.question_label.config(text="")
        self.scale_label.config(text="")
        self.value_label.config(text="")
        self.bar_container.pack_forget()
        self.dots_frame.pack_forget()

        # Build summary text
        summary_lines = []
        for i, field in enumerate(FIELDS):
            val = self.recorded_values[i]
            label = field["scale"][val]
            summary_lines.append(f"{field['name']}: {val} ({label})")

        summary = "\n".join(summary_lines)

        # Calculate encoded byte
        encoded = (
            (self.recorded_values[0] << 6) |
            (self.recorded_values[1] << 4) |
            (self.recorded_values[2] << 2) |
            self.recorded_values[3]
        )

        # Show in count label area
        self.count_label.config(
            text=summary,
            font=("Helvetica Neue", 16),
            justify="left"
        )

        # Log to CSV
        self.log_to_csv(encoded)

        # Update instructions
        self.instruction_label.config(text="tap to log another  •  Q to quit")

        # Show encoded value
        self.timing_label.config(text=f"encoded: {encoded} (0x{encoded:02X})")

    def log_to_csv(self, encoded):
        """Append the entry to the CSV log file."""
        file_exists = os.path.exists(LOG_FILE)

        with open(LOG_FILE, "a", newline="") as f:
            writer = csv.writer(f)

            # Write header if new file
            if not file_exists:
                writer.writerow([
                    "timestamp",
                    "energy",
                    "mood",
                    "stress",
                    "focus",
                    "encoded"
                ])

            writer.writerow([
                datetime.now().isoformat(timespec='seconds'),
                self.recorded_values[0],
                self.recorded_values[1],
                self.recorded_values[2],
                self.recorded_values[3],
                encoded
            ])

        print(f"[{datetime.now().strftime('%H:%M:%S')}] Logged: {self.recorded_values} → encoded: {encoded}")

    def restart(self):
        """Reset and start a new logging session."""
        self.current_field = 0
        self.recorded_values = []
        self.tap_count = 0
        self.cancel_timers()

        # Restore UI elements
        self.bar_container.pack(pady=(0, 30))
        self.count_label.config(font=("Helvetica Neue", 140, "bold"))

        # Recreate dots frame
        self.dots_frame = tk.Frame(self.container, bg=BG_COLOR)
        self.dots_frame.pack(pady=(0, 25))

        self.dots = []
        for i in range(MAX_VALUE + 1):
            dot = tk.Label(
                self.dots_frame,
                text="○",
                font=("Helvetica", 28),
                fg=DIM_COLOR,
                bg=BG_COLOR
            )
            dot.pack(side="left", padx=6)
            self.dots.append(dot)

        self.instruction_label.config(text="tap anywhere  •  space  •  0-3 keys")
        self.timing_label.config(text=f"timeout: {TIMEOUT_MS}ms")

        # Repack in correct order
        self.value_label.pack_forget()
        self.value_label.pack(pady=(0, 30))
        self.scale_label.pack_forget()
        self.scale_label.pack(pady=(0, 0))

        self.show_field()

    def run(self):
        """Start the application."""
        print("\n" + "="*50)
        print("HUMAN PATTERNS - Desktop Prototype")
        print("="*50)
        print(f"Timeout: {TIMEOUT_MS}ms after tap")
        print(f"Initial timeout: {INITIAL_TIMEOUT_MS}ms (allows 0)")
        print(f"Log file: {LOG_FILE}")
        print("="*50 + "\n")

        self.root.mainloop()


# ============================================================
# ENTRY POINT
# ============================================================

if __name__ == "__main__":
    app = HumanPatternsApp()
    app.run()
