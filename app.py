from flask import Flask 


app=Flask(__name__)
@app.route("/",methods=["GET"]) 
def welcome():
    return "Welcome to here...." 
@app.route("/index",methods=["GET"]) 
def welcometoIndex():
    return "Welcome Index page to here...." 
@app.route("/success/<score>",methods=["GET"]) 
def success(score):
    return "the person has pass :"+score 

if __name__=="__main__":
    app.run(debug=True)
 