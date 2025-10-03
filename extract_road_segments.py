import sumolib
import csv
import os

# Load SUMO network file
net = sumolib.net.readNet(r"C:\Yazeen\Coding\Projects\Traffic Monitoring System - Copy\osm.net.xml")  # Ensure correct path

# Ensure 'data' directory exists
data_folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
os.makedirs(data_folder, exist_ok=True)

# Define file path inside 'data' folder
road_segments_path = os.path.join(data_folder, "road_segments.csv")

# Open CSV file for writing
with open(road_segments_path, "w", newline="") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["road_segment_id", "lat", "lon"])  # Header

    # Iterate over all edges in the network
    for edge in net.getEdges():
        edge_id = edge.getID()
        shape = edge.getShape()

        if shape:  # Some edges might not have a shape
            lat, lon = shape[0]  # Get first coordinate of the edge
            writer.writerow([edge_id, lat, lon])

print(f"✅ Road segment mapping saved to {road_segments_path}")
