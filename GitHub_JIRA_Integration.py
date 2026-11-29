import requests
from requests.auth import HTTPBasicAuth
import json
from flask import Flask
app = Flask(__name__)
@app.route('/create_jira', methods=['POST'])

def create_jira():

    url = "https://harishudayakumar.atlassian.net/rest/api/3/issue"

    auth = HTTPBasicAuth("harishmoopor@gmail.com", "ATATT3xFfGF0Fi_KmvdQtC_usJ3DhGUEaqBEKVzHl_I0JUBFvZ_DM2WcaqdOXdc0OwhaROmhxURuCrmGuLLxcou0tFIK25wVK9L4AtLEuZy-GjnUG-0UyuMsXqJS-uGZKnMborN35iC3DprsDutEgrUW8QPJ5WNEqVuyrp9bAmTuYA9S4HHshxU=77A02533")

    headers = {
    "Accept": "application/json",
    "Content-Type": "application/json"
    }

    payload = json.dumps( {
    "fields": {
        "issuetype": {
        "id": "10003"
        },
        "project": {
        "key": "SCRUM"
        },
        "description": {
        "content": [
            {
            "content": [
                {
                "text": "Order entry fails when selecting supplier.",
                "type": "text"
                }
            ],
            "type": "paragraph"
            }
        ],
        "type": "doc",
        "version": 1
        },
        "summary": "Order entry fails when selecting supplier.",
    },
    "update": {}
    } )

    response = requests.request(
    "POST",
    url,
    data=payload,
    headers=headers,
    auth=auth
    )

    print(json.dumps(json.loads(response.text), sort_keys=True, indent=4, separators=(",", ": ")))