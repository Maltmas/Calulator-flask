from flask import Flask,request,render_template, jsonify
import json
app=Flask(__name__)

@app.route ('/')
def home ():
    return "Hellow welcome"

@app.route ('/cal',methods=["GET"])
def calculator ():
    operation=request.json["opration"] 
    number1= request.json["number1"]
    number2= request.json["number2"]

    if operation=="add":
        result = int(number1)+int(number2)
    elif operation=="multiply":
        result = int(number1)*int(number2)
    elif operation=="division":
        result = int(number1)/int(number2)
    else: result = int(number1)-int(number2)
    return jsonify(result)


print (__name__)

if __name__ == '__main__':
    app.run(debug=True)