from flask import Flask
from flask.views import MethodView
from constants import GET, POST, PUT, DELETE, HTTP_STATUS_CODE_200
from settings import DEBUG, PORT


app = Flask(__name__)

class PaymentAPI(MethodView):
    # This class automatically maps methods to functions
    
    def get(self):
        return {'detail': 'Get Method Successfully called!'}, HTTP_STATUS_CODE_200

    def post(self):
        return {'detail': 'Post Method Successfully called!'}, HTTP_STATUS_CODE_200

    def put(self):
        return {'detail': 'Put Method Successfully called!'}, HTTP_STATUS_CODE_200

    def delete(self):
        return {'detail': 'Delete Method Successfully called!'}, HTTP_STATUS_CODE_200



# Register the class as a view
payment_view = PaymentAPI.as_view('payment_api')
app.add_url_rule('/payments', view_func=payment_view, methods=[GET, POST, PUT, DELETE])


if __name__ == '__main__':
    app.run(debug=DEBUG, port=PORT)

