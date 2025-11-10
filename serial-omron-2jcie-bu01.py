from omron_2jcie_bu01 import Omron2JCIE_BU01
import json
import requests
import schedule
import time

url = "http://localhost:1880/api/v1/sensors"
headers = {
  'Content-Type': 'application/json'
}
# Use the correct path for your operating system
sensor = Omron2JCIE_BU01.serial("COM35") # Linux example
# sensor = Omron2JCIE_BU01.serial("COM5") # Windows example

devinfo = sensor.info()

def miner_env():
    data = sensor.latest_data_long()
    # print(devinfo)
    # print(data)
    print("DeviceID: {}" .format(devinfo.serial))
    print("Temperature: {}".format(data.temperature))
    print("Humidity: {}".format(data.humidity))
    print("Light: {}".format(data.light))
    print("Pressure: {}".format(data.pressure))
    print("Noise: {}".format(data.noise))
    print("eTVOC: {}".format(data.eTVOC))
    print("eCO2: {}".format(data.eCO2))
    print("Thi: {}" .format(data.thi))
    print("WBGT: {}".format(data.wbgt))
    print("Vibration: {}".format(data.vibration))
    print("SI: {}".format(data.si))
    print("PGA: {}".format(data.pga))
    print("Seismic_intensity: {}".format(data.seismic_intensity))

    sensors = {
        "deviceID": devinfo.serial,
        "temperature": float(data.temperature),
        "humidity": float(data.humidity),
        "light": int(data.light),
        "pressure": float(data.pressure),
        "noise": float(data.noise),
        "eTVOC": int(data.eTVOC),
        "eCO2": int(data.eCO2),
        "thi": float(data.thi),
        "wbgt": float(data.wbgt),
        "vibration": int(data.vibration),
        "si": float(data.si),
        "pga": int(data.pga),
        "seismic_intensity": float(data.seismic_intensity)
    }

    payload = json.dumps(sensors)

    print("Sensors: ")
    print(sensors)
    response = requests.request("POST", url, headers=headers, data=payload)
    print(response.text)

if __name__ == '__main__':
    miner_env()
    schedule.every(10).seconds.do(miner_env)
    while True:
        schedule.run_pending()
        time.sleep(1)