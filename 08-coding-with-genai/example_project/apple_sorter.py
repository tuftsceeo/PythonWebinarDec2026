"""
apple_sorter.py - the "Count and Crunch" apple sorter, written by GitHub Copilot on camera in Section 8.

LEGO Education lesson "Count and Crunch" (K-2, lesson A127):
https://teach.legoeducation.com/en-us/computer-science/lesson/count-and-crunch
LEGO bricks ("apples") roll down a ramp into a tray in front of the Color Sensor. The tray sits on the
Single Motor: a full turn counterclockwise tips red and yellow apples out to the left, and a full turn
clockwise tips green and blue apples out to the right.

GitHub Copilot in VS Code wrote the code below from the prompt in PROMPT.md, with the LEGO guide
(../ai-instructions) in the project folder. It is unchanged from the video, where it ran on the real model.
Your assistant's version will look different; use the checklist in PROMPT.md to review it.

What a careful review notices (good to discuss with students):
- An apple counts only after the sensor has seen "no color" (an empty tray) since the last apple.
- Readings from while the tray turns are still handled afterwards: it relies on that "no color" to avoid
  counting an apple twice, instead of ignoring what it saw during the turn.
- It saves the CSV and shows the charts only after the full 60 seconds; Ctrl+C skips them.
- It has few comments, although the prompt asked for them. Try: "Add comments a student can follow."

Hardware: Single Motor (the tray) + Color Sensor, built as "Count and Crunch".
Run:      python apple_sorter.py    (sorts for 60 seconds, then saves apple_sorter_log.csv and shows the charts)
Needs:    pip install legoeducation matplotlib
"""
# Webinar: Introducing Python for LEGO Education Computer Science & AI (Tufts CEEO, December 2026), Section 8

import csv
import queue
import time

import legoeducation as le
import matplotlib.pyplot as plt


DURATION_SECONDS = 60
DEGREES_PER_TURN = 360
LOG_FILE = "apple_sorter_log.csv"

COLOR_TO_SIDE = {
    le.LEGO_COLOR_RED: "left",
    le.LEGO_COLOR_YELLOW: "left",
    le.LEGO_COLOR_GREEN: "right",
    le.LEGO_COLOR_BLUE: "right",
}
APPLE_COLORS = (
    le.LEGO_COLOR_RED,
    le.LEGO_COLOR_YELLOW,
    le.LEGO_COLOR_GREEN,
    le.LEGO_COLOR_BLUE,
)


def color_name(color):
    """Return a short name such as RED for a LEGO color number."""
    return le.LEGO_COLOR_NAME_MAP[color].removeprefix("LEGO_COLOR_")


def save_log(apples):
    with open(LOG_FILE, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["time", "color", "side"])
        for elapsed, color, side in apples:
            writer.writerow([f"{elapsed:.3f}", color_name(color), side])


def print_statistics(apples):
    print("\nApple counts:")
    for color in APPLE_COLORS:
        count = sum(1 for _, apple_color, _ in apples if apple_color == color)
        percent = count / len(apples) * 100 if apples else 0
        print(f"  {color_name(color).title()}: {count} ({percent:.1f}%)")

    apples_per_minute = len(apples) / (DURATION_SECONDS / 60)
    print(f"Apples per minute: {apples_per_minute:.1f}")

    intervals = [
        later[0] - earlier[0]
        for earlier, later in zip(apples, apples[1:])
    ]
    if intervals:
        average_interval = sum(intervals) / len(intervals)
        print(f"Average time between apples: {average_interval:.2f} seconds")
    else:
        print("Average time between apples: not enough apples to calculate")


def show_charts(apples):
    figure, (running_ax, interval_ax) = plt.subplots(2, 1, figsize=(10, 8))

    # Keep one running-total line for each apple color, including colors not seen.
    for color in APPLE_COLORS:
        times = [0.0]
        totals = [0]
        total = 0
        for elapsed, apple_color, _ in apples:
            if apple_color == color:
                total += 1
                times.append(elapsed)
                totals.append(total)
        times.append(DURATION_SECONDS)
        totals.append(total)
        running_ax.step(
            times,
            totals,
            where="post",
            color=le.LEGO_COLOR_HEX_MAP[color],
            label=color_name(color).title(),
        )

    running_ax.set_title("Running Total of Each Apple Color")
    running_ax.set_xlabel("Time (seconds)")
    running_ax.set_ylabel("Apples sorted")
    running_ax.set_xlim(0, DURATION_SECONDS)
    running_ax.grid(True, alpha=0.3)
    running_ax.legend()

    intervals = [
        later[0] - earlier[0]
        for earlier, later in zip(apples, apples[1:])
    ]
    interval_ax.set_title("Time Between Apples")
    interval_ax.set_xlabel("Time between apples (seconds)")
    interval_ax.set_ylabel("Number of intervals")
    if intervals:
        interval_ax.hist(
            intervals,
            bins=min(10, len(intervals)),
            color=le.LEGO_COLOR_HEX_MAP[le.LEGO_COLOR_YELLOW],
            edgecolor=le.LEGO_COLOR_HEX_MAP[le.LEGO_COLOR_RED],
        )
    else:
        interval_ax.text(
            0.5,
            0.5,
            "Not enough apples to calculate intervals",
            ha="center",
            va="center",
            transform=interval_ax.transAxes,
        )

    figure.tight_layout()
    plt.show()


def main():
    motor = le.SingleMotor()
    sensor = le.ColorSensor()
    apples = []
    callback_registered = False

    try:
        motor.connect()
        sensor.connect()
        if not (motor.connected and sensor.connected):
            print("Could not connect to both the Single Motor and Color Sensor.")
            return

        events = queue.Queue()

        def on_sensor_data(data):
            # Record readings here; hardware commands belong in the main loop.
            for item in le.device_notification_parser(data):
                if isinstance(item, le.ColorSensorNotification):
                    events.put((time.monotonic(), item.color))

        sensor.set_notification_callback(on_sensor_data)
        callback_registered = True
        start_time = time.monotonic()
        deadline = start_time + DURATION_SECONDS
        ready_for_apple = True
        print(f"Sorting apples for {DURATION_SECONDS} seconds...")

        while True:
            remaining = deadline - time.monotonic()
            try:
                # After the minute ends, drain any readings captured before it.
                reading_time, color = events.get(timeout=max(0, remaining))
            except queue.Empty:
                break

            if reading_time >= deadline:
                break

            if color == le.LEGO_COLOR_NOCOLOR:
                ready_for_apple = True
                continue

            side = COLOR_TO_SIDE.get(color)
            if side is None or not ready_for_apple:
                continue

            ready_for_apple = False
            direction = (
                le.MOTOR_MOVE_DIRECTION_COUNTERCLOCKWISE
                if side == "left"
                else le.MOTOR_MOVE_DIRECTION_CLOCKWISE
            )
            motor.light_color(color)
            motor.beep()
            motor.motor_run_for_degrees(DEGREES_PER_TURN, direction=direction)
            apples.append((reading_time - start_time, color, side))

    finally:
        if callback_registered and sensor.connected:
            sensor.set_notification_callback(None)
        if motor.connected:
            motor.motor_stop()
        if sensor.connected:
            sensor.disconnect()
        if motor.connected:
            motor.disconnect()

    save_log(apples)
    print(f"Saved {len(apples)} apples to {LOG_FILE}.")
    print_statistics(apples)
    show_charts(apples)


if __name__ == "__main__":
    main()
