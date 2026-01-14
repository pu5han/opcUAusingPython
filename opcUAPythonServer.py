import sys
sys.path.insert(0, "..")
import time
from opcua import ua, Server

if __name__ == "__main__":

    # setup our server
    print("Initializing OPC UA Server...")
    server = Server()
    server.set_endpoint("opc.tcp://0.0.0.0:4840/freeopcua/server/")
    print("Endpoint set to opc.tcp://0.0.0.0:4840/freeopcua/server/")

    # setup our own namespace, not really necessary but should as spec
    uri = "http://examples.freeopcua.github.io"
    idx = server.register_namespace(uri)
    print(f"Namespace registered: {uri} (Index: {idx})")

    # get Objects node, this is where we should put our nodes
    objects = server.get_objects_node()

    # populating our address space
    myobj = objects.add_object(idx, "MyObject")
    myvar = myobj.add_variable(idx, "MyVariable", 6.7)
    myvar.set_writable()    # Set MyVariable to be writable by clients
    print("Address space populated with MyObject and MyVariable.")

    # starting!
    server.start()
    print("Server started!")

    try:
        count = 0
        # while True:
        while count<10:
            time.sleep(1)
            count += 0.1
            myvar.set_value(count)
            print(f"Updated MyVariable value: {count:.1f}")
    finally:
        #close connection, remove subscriptions, etc
        print("Stopping server...")
        server.stop()