import base64
import json
import requests

from flask import Flask, request
from flask_restful import Resource, Api


# TODO: Authenticate request
class RoutingView(Resource):

    def post(self):

        service = {
            0: 'http://detective-pandas-service:5002/dps',
            1: 'http://detective-spark-service:5001/ddl',
        }

        print('request', json.loads(request.data))
        request_data = json.loads(request.data)
        data_id = request_data['stages'][0]['attribute']['data_id']

        # encode base64 code to path in case of cloud service otherwise use the id
        if request_data['service'] == 1:
            data_id = base64.b64decode(data_id)
            data_id = data_id.decode('utf-8')

        payload = {'data_id': data_id, 'stages': request_data['stages']}
        print(payload)

        r = requests.post(service[request_data['service']], data=json.dumps(payload))
        if r.status_code == 200:
            return {'data': json.loads(r.text)["data"]}
        else:
            print(f'{r.status_code}: {r.text}')
            return {'data': request_data['stages']}

    def get(self):
        return {'service': ["router"]}



