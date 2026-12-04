select vehicle_type as type, avg(average_speed) as speed_avg
from {{ source('raw', 'vehicles') }}
group by vehicle_type
