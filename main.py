import csv
import json

def json2csw(file_name, data_type):
    file_path = "C:/Users/Tommy/Downloads/incident.json"
    try:
        with open(file_path, "r") as file:
            extract = json.load(file)
    except FileExistsError:
        print("file already exists")
    except FileNotFoundError:
        print("file not found")

    final_file = [["alertId", "machineId", "firstActivity", f"{data_type}"]]

    for i in range(0,4):
        index = len(extract["alerts"][i]["entities"][f"{data_type}"])
        for x in range(index):
            alertid = extract["alerts"][i]["alertId"]
            machineId = extract["alerts"][i]["machineId"]
            firstActivity = extract["alerts"][i]["firstActivity"]
            data_instense = extract["alerts"][i]["entities"][f"{data_type}"][x]
            current_alert = []
            current_alert.extend([alertid,machineId,firstActivity,data_instense])
            final_file.append(current_alert)


    file_path = f"C:/Users/Tommy/desktop/{file_name}.csv"
    try:
        with open(file_path, "w") as file:
            writer = csv.writer(file,quotechar='"', quoting=csv.QUOTE_ALL)
            for row in final_file:
                writer.writerow(row)
    except FileExistsError:
        print("file already exists")

json2csw("done1", "domains")
json2csw("done2", "fileHashes")
json2csw("done3", "ips")
json2csw("done4", "processes")


