select vehicle_type as type, avg(distance) as dist_avg
from {{ source('raw', 'vehicles') }}
group by vehicle_type
