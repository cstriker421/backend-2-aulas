from concurrent import futures
import grpc
import main_pb2
import main_pb2_grpc

class CubeServicer(main_pb2_grpc.CubeServiceServicer):
    """Server-side implementation of the CubeService RPC."""

    def GetCube(self, request, context):
        result = request.number ** 3
        print(f"[Server] Received: {request.number} → Cube: {result}")
        return main_pb2.CubeReply(result=result)

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    main_pb2_grpc.add_CubeServiceServicer_to_server(CubeServicer(), server)
    server.add_insecure_port("[::]:50051")
    server.start()
    print("[Server] CubeService listening on port 50051...")
    server.wait_for_termination()

if __name__ == "__main__":
    serve()