from datetime import datetime
import json

# FORMAT 1 -> data1.json
# Keys in data1.json: "deviceId", "timeStamp" (ISO format), "temp"
def unify_format_1(data):
    unified = []
    for item in data:
        # Task: Convert ISO timestamp string to milliseconds integer
        # We replace 'Z' to ensure Python's fromisoformat handles UTC correctly
        ts_ms = int(datetime.fromisoformat(item["timeStamp"].replace('Z', '+00:00')).timestamp() * 1000)

        unified.append({
            "device_id": item["deviceId"],
            "timestamp": ts_ms,
            "temperature": item["temp"]
        })
    return unified

# FORMAT 2 -> data2.json
# Keys in data2.json: "id", "time" (already milliseconds), "temperature"
def unify_format_2(data):
    unified = []
    for item in data:
        # Task: Map keys to match the final target format
        unified.append({
            "device_id": item["id"],
            "timestamp": item["time"],
            "temperature": item["temperature"]
        })
    return unified

# TESTING
if __name__ == "__main__":
    with open("data1.json") as f:
        d1 = json.load(f)
    with open("data2.json") as f:
        d2 = json.load(f)

    result1 = unify_format_1(d1)
    result2 = unify_format_2(d2)

    print("Unified Format 1:", result1)
    print("Unified Format 2:", result2)

# Combine both unified outputs
    final_output = result1 + result2
    print("Final Unified Output:", final_output)

# Save final output into output.json
    with open("output.json", "w") as f:
      json.dump(final_output, f, indent=4)