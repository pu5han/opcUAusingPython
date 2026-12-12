import sys
sys.path.insert(0, "..")
import time
from opcua import ua, Server

if __name__ == "__main__":

    # setup our server
    print("Initializing OPC UA Server...")
    server = Server()
    server.set_endpoint("opc.tcp://0.0.0.0:4840/freeopcua/server/")
    print("Listening on opc.tcp://0.0.0.0:4840/freeopcua/server/")
    print("Remote client URL: opc.tcp://<server-private-IP>:4840/freeopcua/server/")

    # setup our own namespace, not really necessary but should as spec
    uri = "http://examples.freeopcua.github.io"
    idx = server.register_namespace(uri)
    print(f"Namespace registered: {uri} (Index: {idx})")

    # get Objects node, this is where we should put our nodes
    objects = server.get_objects_node()

    # populating our address space
    myobj = objects.add_object(idx, "MyObject")

    def add_tag(parent, name, value, data_type, path):
        variable = parent.add_variable(idx, name, value, varianttype=data_type)
        variable.set_writable()
        print(
            f"Tag {path}: type={data_type.name}, "
            f"NodeId={variable.nodeid.to_string()}, value={value!r}"
        )
        return variable

    controls = myobj.add_folder(idx, "Controls")
    production = controls.add_folder(idx, "Production")
    process = myobj.add_folder(idx, "Process")
    measurements = process.add_folder(idx, "Measurements")
    area1 = myobj.add_folder(idx, "Area1")
    line1 = area1.add_folder(idx, "Line1")
    station1 = line1.add_folder(idx, "Station1")
    device_info = myobj.add_folder(idx, "DeviceInfo")

    myvar = add_tag(
        myobj, "MyVariable", 6.7, ua.VariantType.Float, "MyObject/MyVariable"
    )
    add_tag(
        station1, "Running", True, ua.VariantType.Boolean,
        "MyObject/Area1/Line1/Station1/Running"
    )
    add_tag(
        controls, "SignedInput", -12, ua.VariantType.Int16,
        "MyObject/Controls/SignedInput"
    )
    add_tag(
        production, "UnsignedInput", 12, ua.VariantType.UInt16,
        "MyObject/Controls/Production/UnsignedInput"
    )
    add_tag(
        controls, "CycleCount", -12345, ua.VariantType.Int32,
        "MyObject/Controls/CycleCount"
    )
    add_tag(
        production, "TotalParts", 123456, ua.VariantType.UInt32,
        "MyObject/Controls/Production/TotalParts"
    )
    add_tag(
        measurements, "Temperature", 23.5, ua.VariantType.Double,
        "MyObject/Process/Measurements/Temperature"
    )
    add_tag(
        device_info, "DeviceName", "OPC-UA Demo", ua.VariantType.String,
        "MyObject/DeviceInfo/DeviceName"
    )
    print("Address space populated with simulated tags.")

    # starting!
    server.start()
    print("Server started!")

    try:
        count = 0
        # while True:
        while count<30:
            time.sleep(2)
            count += 0.1
            myvar.set_value(count, ua.VariantType.Float)
            print(f"Updated MyVariable value: {count:.1f}")
    finally:
        #close connection, remove subscriptions, etc
        print("Stopping server...")
        server.stop()



# The hierarchy might look like this:

# Objects
# └── Plant
# ├── Status
# │ └── IO
# │ └── PumpRunning (Boolean)
# ├── Measurements
# ├── Temperature (Float)
# └── Pressure (Double)
# I should ensure that tag types vary across levels 
# and keep the structure clean and reusable.