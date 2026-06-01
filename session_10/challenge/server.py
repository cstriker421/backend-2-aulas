from concurrent import futures
import time
import grpc
import main_pb2
import main_pb2_grpc

class CubeStreamServicer(main_pb2_grpc.CubeStreamServiceServicer):
    """
    Server-side streaming: yields one reply per integer in [1, upper_bound].
    Each reply carries the integer and its cube.
    """

    def GetCubeStream(self, request, context):
        upper = request.upper_bound
        print(f"[Server] Streaming cubes for 1 .. {upper}")

        for n in range(1, upper + 1):
            cube = float(n ** 3)
            print(f"[Server]  → sending n={n}, cube={cube}")
            yield main_pb2.CubeStreamReply(number=n, cube=cube)
            time.sleep(0.1)  # Simulates work / pacing between messages

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    main_pb2_grpc.add_CubeStreamServiceServicer_to_server(CubeStreamServicer(), server)
    server.add_insecure_port("[::]:50052")
    server.start()
    print("[Server] CubeStreamService listening on port 50052...")
    server.wait_for_termination()

if __name__ == "__main__":
    serve()