from flask import Flask
from flask_restful import Api
from views.routing import RoutingView

app = Flask(__name__)
api = Api(app)

# url path
api.add_resource(RoutingView, '/gate')

# run app
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5003, debug=True)