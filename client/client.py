import grpc
from generated import collab_pb2, collab_pb2_grpc

channel = grpc.insecure_channel('localhost:50051')
stub = collab_pb2_grpc.CollaborationStub(channel)

def run():
    login_resp = stub.login(collab_pb2.LoginRequest(username="user", password="pass"))
    print("Login:", login_resp.status, login_resp.token)

    post_resp = stub.post(collab_pb2.PostRequest(token=login_resp.token, type="query", data="Summarize our meeting notes"))
    print("Post:", post_resp.status)

if __name__ == "__main__":
    run()