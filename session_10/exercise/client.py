import grpc
import main_pb2
import main_pb2_grpc

def get_cube(stub, number: float) -> float:
    response = stub.GetCube(main_pb2.CubeRequest(number=number))
    return response.result

def run():
    with grpc.insecure_channel("localhost:50051") as channel:
        stub = main_pb2_grpc.CubeServiceStub(channel)

        test_values = [2, 3, -4, 0.5, 10]
        for n in test_values:
            result = get_cube(stub, n)
            print(f"[Client] cube({n}) = {result}")

if __name__ == "__main__":
    run()