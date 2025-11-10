from omron_2jcie_bu01 import Omron2JCIE_BU01
import asyncio

# Replace with the MAC address of your 2JCIE-BU sensor
# Example: "AA:BB:CC:DD:EE:FF"
SENSOR_MAC_ADDRESS = "C9:4A:63:6D:A7:8A"


async def main():
    # Initialize the sensor object for BLE communication
    sensor = Omron2JCIE_BU01.ble(SENSOR_MAC_ADDRESS)

    try:
        # Read the latest sensing data and calculation data
        data1 = await sensor.latest_sensing_data()
        data2 = await sensor.latest_calculation_data()

        print("Sensing Data:", data1)
        print("Calculation Data:", data2)

        # Example of setting up notifications (optional)
        # def on_notify(sender, tpl):
        #     print(f"Notification from {sender}: {tpl}")

        # await sensor.start_notify(0x5012, on_notify) # Replace with the correct characteristic UUID
        # await asyncio.sleep(5)
        # await sensor.stop_notify(0x5012)

    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        # The library should handle the connection/disconnection internally for simple reads
        pass


# Run the asynchronous main function
if __name__ == "__main__":
    asyncio.run(main())
