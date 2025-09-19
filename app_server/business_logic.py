import requests

def processBusinessRequest(requestId, payload, context):
    if payload['type'] == 'edit':
        # Simulate Raft log append
        print(f"Appending log: {payload['data']}")
        return "Edit processed"
    elif payload['type'] == 'query':
        response = requests.post("http://localhost:8000/getLLMAnswer", json={
            "requestId": requestId,
            "query": payload['data'],
            "context": context
        })
        return response.json()['answer']