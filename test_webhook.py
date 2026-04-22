import requests

user_message = "Tell me about Machine Learning?"
request_message = {'message' : user_message}


url = "http://localhost:5678/webhook-test/9ba65113-0a24-4ef8-8e09-3ec1031062f7"

try:
    response = requests.post(url, json=request_message)
    
    if response.status_code == 200:
        
        json_data = response.json()
        
        text_output = json_data[0].get("output", "No output found")
        
        print(text_output)
    else:
        print(f"Error {response.status_code}: {response.text}")

except Exception as e:
    print(f"Connection Error: {e}")