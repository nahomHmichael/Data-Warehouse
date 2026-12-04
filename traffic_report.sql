\pset format html
\pset footer off
\C 'Traffic overview'
SELECT
    (SELECT count(*) FROM raw.vehicles) AS vehicles,
    (SELECT count(*) FROM raw.trajectory_points) AS observations;
\C 'Traffic by vehicle type'
SELECT
    points.type AS vehicle_type,
    points.data_count AS observations,
    round(speed.speed_avg::numeric, 2) AS mean_vehicle_speed,
    round(distance.dist_avg::numeric, 2) AS mean_vehicle_distance
FROM analytics.data_point_count AS points
JOIN analytics.vehicle_avg_speed_per_type AS speed USING (type)
JOIN analytics.vehicle_avg_distance_traveled AS distance USING (type)
ORDER BY vehicle_type;
