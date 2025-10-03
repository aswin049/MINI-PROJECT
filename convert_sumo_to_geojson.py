import xml.etree.ElementTree as ET
import json
import os

# Define file paths
sumo_net_file = "osm.net.xml"
output_geojson = "static/road_segments.geojson"

def parse_sumo_network(xml_file):
    tree = ET.parse(xml_file)
    root = tree.getroot()
    road_segments = {}

    for edge in root.findall(".//edge"):
        edge_id = edge.get("id")
        shape = edge.find("lane").get("shape") if edge.find("lane") is not None else None
        
        if shape:
            coordinates = [[float(coord) for coord in point.split(",")] for point in shape.split()]
            road_segments[edge_id] = coordinates

    return road_segments

def save_to_geojson(road_segments, output_file):
    geojson = {
        "type": "FeatureCollection",
        "features": []
    }
    
    for road_id, coords in road_segments.items():
        feature = {
            "type": "Feature",
            "properties": {"road_segment_id": road_id},
            "geometry": {
                "type": "LineString",
                "coordinates": coords
            }
        }
        geojson["features"].append(feature)
    
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    with open(output_file, "w") as f:
        json.dump(geojson, f, indent=4)

if __name__ == "__main__":
    road_segments = parse_sumo_network(sumo_net_file)
    save_to_geojson(road_segments, output_geojson)
    print(f"GeoJSON saved to {output_geojson}")