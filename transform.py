def parse_data(data):
    earthquake = []

    for feature in data["features"]:
        props = feature["properties"]
        geo = feature["geometry"]
        earthquake.append({
            "time":props["time"],
            "place":props["place"],
            "magnitude":props["mag"],
            "latitude":geo["coordinates"][1],
            "longitude":geo["coordinates"][0],
            "depth":geo["coordinates"][2]
        })

    return earthquake