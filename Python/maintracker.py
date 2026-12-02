
import json
from datetime import datetime
from tracker import get_travel_record

# Create a list of travel records
records = [
    get_travel_record("Kochi", "Beautiful backwaters", "05-06-2022"),
    get_travel_record("Munnar", "Enjoyed the mountains", "10-07-2023"),
    get_travel_record("Goa", "Amazing beaches", "15-12-2024")
]

# Convert date into readable format
for record in records:
    date_obj = datetime.strptime(record["visit_date"], "%d-%m-%Y")
    record["visit_date"] = date_obj.strftime("%B %d, %Y")

# Convert Python list into JSON string
json_data = json.dumps(records, indent=4)

print("JSON DATA:")
print(json_data)

# Parse JSON back into Python object
python_data = json.loads(json_data)

# Display each record on a separate line
print("\nTravel Records:")

for record in python_data:
    print(
        "City: {}, Comment: {}, Date: {}".format(
            record["city"],
            record["comment"],
            record["visit_date"]
        )
    )
