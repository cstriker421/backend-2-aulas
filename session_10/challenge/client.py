import grpc
import main_pb2
import main_pb2_grpc

def stream_cubes(stub, upper_bound: int):
    """Iterate over the server-side stream and print each reply as it arrives."""
    request = main_pb2.CubeStreamRequest(upper_bound=upper_bound)

    print(f"[Client] Requesting cube stream for 1 .. {upper_bound}")
    for reply in stub.GetCubeStream(request):
        print(f"[Client]  ← n={reply.number:>3}, cube={reply.cube}")

def run():
    with grpc.insecure_channel("localhost:50052") as channel:
        stub = main_pb2_grpc.CubeStreamServiceStub(channel)
        stream_cubes(stub, upper_bound=6)

if __name__ == "__main__":
    run()