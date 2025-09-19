import grpc
from concurrent import futures
from generated import collab_pb2, collab_pb2_grpc
from app_server.business_logic import processBusinessRequest

class CollaborationServicer(collab_pb2_grpc.CollaborationServicer):
    def login(self, request, context):
        return collab_pb2.LoginResponse(status="success", token="abc123")

    def logout(self, request, context):
        return collab_pb2.Status(status="logged out")

    def post(self, request, context):
        result = processBusinessRequest("req1", {"type": request.type, "data": request.data}, {})
        return collab_pb2.Status(status=result)

    def get(self, request, context):
        return collab_pb2.GetResponse(status="ok", items=[])

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    collab_pb2_grpc.add_CollaborationServicer_to_server(CollaborationServicer(), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    server.wait_for_termination()

if __name__ == "__main__":
    serve()