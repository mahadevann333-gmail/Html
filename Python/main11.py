
import json
from datetime import datetime
from tripdata import get_trip_details

# Get trip details
trips = get_trip_details()

# Convert and format dates
for trip in trips:
    date_object = datetime.strptime(trip["date"], "%d-%m-%Y")

    formatted_date = date_object.strftime("%B %d, %Y")

    trip["date"] = formatted_date

# Convert list into JSON string
json_data = json.dumps(trips, indent=4)

# Print JSON data
print(json_data)
