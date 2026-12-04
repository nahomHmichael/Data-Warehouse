{{ config(materialized='table') }}

select
    v.track_id, v.vehicle_type as type, v.distance as traveled_d,
    v.average_speed as avg_speed, p.latitude as lat, p.longitude as lon,
    p.speed, p.longitudinal_acceleration as lon_acc,
    p.lateral_acceleration as lat_acc, p.elapsed_time as time
from {{ source('raw', 'vehicles') }} v
join {{ source('raw', 'trajectory_points') }} p on v.track_id = p.track_id
