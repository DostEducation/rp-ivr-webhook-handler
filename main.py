import functions_framework
from google.cloud import tasks_v2
import os
import json
from google.cloud.functions import background_function


SERVICE_ACCOUNT_EMAIL = os.environ.get("SERVICE_ACCOUNT_EMAIL")
PROJECT = os.environ.get("GCP_PROJECT_NAME")
QUEUE = os.environ.get("GCP_QUEUE_NAME")
LOCATION = os.environ.get("GCP_RESOURCE_LOCATION")
TARGET_FUNCTION_URL = os.environ.get("TARGET_FUNCTION_URL")
#TASK_NAME = os.environ.get("GCP_QUEUE_NAME") + "_task"

@functions_framework.http
def handle(req):
    return redirect_post(req)
    payload = json.dumps(req.get_json())

    # print('Here we are getting started with logs')
    # print(payload)
    # print('upper -> payload')
    # client = tasks_v2.CloudTasksClient()
    # parent = client.queue_path(PROJECT, LOCATION, QUEUE)
    # print(parent)
    # print('upper -> parent')
    # task = {
    #     "http_request": {  # Specify the type of request.
    #         "http_method": tasks_v2.HttpMethod.POST,
    #         "url": TARGET_FUNCTION_URL,  # The full url path that the task will be sent to.
    #         "body": payload.encode('utf-8'),
    #         "headers": {"Content-type": "application/json"}
    #     }
    # }
    # print(task)
    # print('task')

    # response = client.create_task(request={"parent": parent, "task": task})
    # print('Response we got from queue');
    # print(response)
    # return "Success"

def redirect_post(req):
    try:
        print("Making the post call")
            data = req.get_json()
            # Call the other cloud function in the background
            background_function('kookoo-callback-staging', data)
            # Return a response to the client
        return response
    except Exception as e:
        print("Exception occured with post ")
        print(e)
    