import csv
from collections import defaultdict

DATA_FILE_PATH = '/workspace/week1/spot_patrol_data.csv'

#Load Data
def load_patrol_data(filepath):
    """Reads CSV file and returns a list of row dictionaries."""
    with open(filepath, mode='r', encoding='utf-8') as csv_file:
        return list(csv.DictReader(csv_file))

#Find Faults
def find_faults(telemetry_data):
    """Identifies faults in rows where status is not 'OK'"""
    faults = [row for row in telemetry_data if row['status'] != 'OK']
    for row in faults:
        print(f"Fault found: {row}")
    return faults

#Per-Sensor Averages
def sensor_averages(telemetry_data):
    sensor_totals = defaultdict(float)
    sensor_counts = defaultdict(int)
    
    for row in telemetry_data:
        sensor = row['sensor_id']
        current_value = float(row['value'])
        sensor_totals[sensor] += current_value
        sensor_counts[sensor] += 1
        
    averages_list = []
    for sensor_id in sensor_totals:
        total = sensor_totals[sensor_id]
        count = sensor_counts[sensor_id]
        calculated_average = round(total / count, 2)
        averages_list.append((sensor_id, calculated_average))
        
    return averages_list

#Write Report File
def write_report(summary, faults, sorted_averages, output_filepath):
    try:
        with open(output_filepath, mode='w', encoding='utf-8') as report_file:
            report_file.write("\n")
            report_file.write("==================================================\n")
            report_file.write("             SPOT PATROL MISSION REPORT           \n")
            report_file.write("==================================================\n\n")
            
            report_file.write("--- MISSION SUMMARY ---\n")
            report_file.write(f"Unique Laps      : {summary['total_laps']}\n")
            report_file.write(f"Unique Waypoints : {summary['total_waypoints']}\n")
            report_file.write(f"Sensor Types     : {summary['total_sensors']}\n\n")
            
            report_file.write("--- DETECTED FAULTS ---\n")
            report_file.write(f"Total Faults Found: {len(faults)}\n")
            for fault in faults:
                report_file.write(f"Lap {fault['lap']}, Waypoint {fault['waypoint']}, Sensor {fault['sensor_id']}: {fault['status']} ({fault['value']} {fault['unit']})\n")
            report_file.write("\n")
            
            report_file.write("--- SENSOR AVERAGES (HIGHEST TO LOWEST) ---\n")
            for sensor_id, avg in sorted_averages:
                report_file.write(f"Sensor {sensor_id}: {avg}\n")
    except Exception as e:
        print(f"Error writing file: {e}")


def main():
    try:
       #Load data
        data = load_patrol_data(DATA_FILE_PATH)
        print(f"Loaded {len(data)} rows of telemetry data.")

        
        unique_laps = set()
        unique_waypoints = set()
        unique_sensors = set()

        for row in data:
            unique_laps.add(row['lap'])
            unique_waypoints.add(row['waypoint'])
            unique_sensors.add(row['sensor_id'])

        summary_metrics = {
            'total_laps': len(unique_laps),
            'total_waypoints': len(unique_waypoints),
            'total_sensors': len(unique_sensors)
        }

       #Process remaining functions
        fault_rows = find_faults(data)
        print(f"Total faults found: {len(fault_rows)}")

        raw_averages = sensor_averages(data)
        sorted_averages = sorted(raw_averages, key=lambda x: x[1], reverse=True)

        #Generate the final file report
        write_report(summary_metrics, fault_rows, sorted_averages, "mission_report.txt")
        print("Success: mission_report.txt has been generated!")

    except Exception as e:
        print(f"Main execution block error: {e}")

if __name__ == "__main__":
    main()
