# tee ratkaisu tänne
# Write your solution here
import math


def get_station_data(filename: str):
    with open(filename) as f:
        lines = f.read().strip().split("\n")

    station_data = {}
    for line in lines[1:]:
        parts = line.split(";")
        station_name = parts[3]
        coordinates = (float(parts[0]), float(parts[1]))
        station_data[station_name] = coordinates
    return station_data


def distance(stations: dict, station1: str, station2: str):
    x_km = (stations[station1][0] - stations[station2][0]) * 55.26
    y_km = (stations[station1][1] - stations[station2][1]) * 111.2
    distance_km = math.sqrt(x_km**2 + y_km**2)
    return distance_km


def greatest_distance(stations: dict):
    result = ("", "", 0)
    for station_1 in stations:
        for station_2 in stations:
            d = distance(stations, station_1, station_2)
            if d > result[2]:
                result = (station_1, station_2, d)
    return result


# test
if __name__ == "__main__":
    stations = get_station_data("stations1.csv")
    d = distance(stations, "Designmuseo", "Hietalahdentori")
    print(d)
    d = distance(stations, "Viiskulma", "Kaivopuisto")
    print(d)

    print()

    station1, station2, greatest = greatest_distance(stations)
    print(station1, station2, greatest)
