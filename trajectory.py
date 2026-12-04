"""Parse pNEUMA vehicle rows containing repeated six-column observations."""

import csv
import math


def parse_row(line: str):
    fields = [field.strip() for field in next(csv.reader([line], delimiter=";"), [])]
    if fields and fields[-1] == "":
        fields.pop()
    if len(fields) < 10 or (len(fields) - 4) % 6:
        raise ValueError("Expected vehicle metadata followed by complete trajectory points")
    track_id, kind, distance, average_speed = fields[:4]
    if not kind:
        raise ValueError("Vehicle type is required")
    numbers = [float(value) for value in (distance, average_speed, *fields[4:])]
    if not all(math.isfinite(number) for number in numbers):
        raise ValueError("Trajectory contains a non-finite number")
    vehicle = (int(track_id), kind, *numbers[:2])
    points = tuple(tuple(numbers[i:i + 6]) for i in range(2, len(numbers), 6))
    return vehicle, points
