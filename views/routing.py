import json
import requests

from flask import Flask, request
from flask_restful import Resource


# TODO: Authenticate request
class RoutingView(Resource):

    @staticmethod
    def get_service_url(url, keyword):

        # function to define whether a stage is send to spark-module or to pandas module
        if (url == "") and (keyword == "dss"):
            return "http://detective-pandas-service/ddl"
        elif (url != "") and (keyword == "dss"):
            return "http://detective-spark-service/ddl"
        elif (url == "") and (keyword == "dps"):
            return "http://detective-pandas-service/ddl"
        else:
            return ""

    @staticmethod
    def request_stage_processing(url, stages):
        headers = {'content-type': 'application/json'}
        r = requests.post(url, data=json.dumps(stages), headers=headers)
        if r.status_code is 200:
            return json.loads(r.text)["data"]
        else:
            print(r.status_code, "processing was not successful!")
            return stages

    def get(self):
        r = requests.get("http://detective-spark-service/ddl")
        print(r.status_code, r.text)
        return {"response": [json.loads(r.text)]}

    def post(self):

        # check request data for type of data this is defined by URL and keyword
        request_data = json.loads(request.data)
        url = request_data["url"]
        keyword = request_data["type"]

        # get service url based on keyword and url and check whether the output fine
        service_url = self.get_service_url(url, keyword)
        if service_url != "":
            request_data["data"] = self.request_stage_processing(service_url, request_data["stages"])
        else:
            print("service_url was not defined therefore no stage processing was possible, check type and url handed"
                  "over")
        return request_data



