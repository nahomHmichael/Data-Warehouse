"""Load one complete trajectory snapshot in a single PostgreSQL transaction."""

import argparse
import os
from pathlib import Path

from trajectory import parse_row


def load_snapshot(connection, source: Path):
    with connection.transaction(), connection.cursor() as cursor:
        cursor.execute("CREATE SCHEMA IF NOT EXISTS raw")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS raw.vehicles (
                track_id bigint PRIMARY KEY, vehicle_type text NOT NULL,
                distance double precision NOT NULL, average_speed double precision NOT NULL
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS raw.trajectory_points (
                track_id bigint REFERENCES raw.vehicles, point_index integer,
                latitude double precision, longitude double precision, speed double precision,
                longitudinal_acceleration double precision, lateral_acceleration double precision,
                elapsed_time double precision, PRIMARY KEY (track_id, point_index)
            )
        """)
        cursor.execute("TRUNCATE raw.trajectory_points, raw.vehicles")
        vehicles = points = 0
        with source.open(encoding="utf-8-sig") as stream:
            header = next(stream, "")
            if header.split(";")[0].strip().lower() != "track_id":
                raise ValueError("Expected a pNEUMA header starting with track_id")
            for number, line in enumerate(stream, start=2):
                if not line.strip():
                    continue
                try:
                    vehicle, observations = parse_row(line)
                except ValueError as exc:
                    raise ValueError(f"Invalid trajectory at line {number}: {exc}") from exc
                cursor.execute("INSERT INTO raw.vehicles VALUES (%s, %s, %s, %s)", vehicle)
                cursor.executemany(
                    "INSERT INTO raw.trajectory_points VALUES (%s,%s,%s,%s,%s,%s,%s,%s)",
                    [(vehicle[0], index, *point) for index, point in enumerate(observations)],
                )
                vehicles += 1
                points += len(observations)
        if not vehicles:
            raise ValueError("Refusing to replace the warehouse with an empty snapshot")
        return vehicles, points


def main():
    import psycopg

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    args = parser.parse_args()
    with psycopg.connect(os.environ["TRAFFIC_DATABASE_URL"]) as connection:
        vehicles, points = load_snapshot(connection, args.source)
    print(f"Loaded {vehicles} vehicles and {points} points")


if __name__ == "__main__":
    main()
