import csv, random
from services.sensor_simulator import simulate_sensor_data
from utils.constants import EMERGENCY_TYPES
from config.settings import DATASET_PATH

def generate_dataset(rows_per_class=100):
    records=[]
    for label in EMERGENCY_TYPES:
        for _ in range(rows_per_class):
            records.append(simulate_sensor_data(label))
    random.shuffle(records)
    fields=["timestamp","vehicle_id","speed","acceleration","brake_pressure",
            "steering_angle","battery_temperature","battery_voltage",
            "obstacle_distance","weather","road_condition","traffic_density",
            "gps_latitude","gps_longitude","emergency_type"]
    DATASET_PATH.parent.mkdir(exist_ok=True)
    with open(DATASET_PATH,"w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(records)
    return DATASET_PATH,len(records)

if __name__=="__main__":
    p,n=generate_dataset(100); print(f"Generated {n} rows at {p}")
