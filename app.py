from flask import Flask,render_template,request
app=Flask(__name__)
@app.route("/")
def home():
    return render_template('index.html')

@app.route("/login",methods=['POST'])
def login():
    name=request.form["name"]
    physics_marks=int(request.form["physicsmarks"])
    chemistry_marks=int(request.form["chemistrymarks"])
    maths_marks=int(request.form["mathsmarks"])
    
    totalMarks=physics_marks+chemistry_marks+maths_marks
    percentage=(totalMarks/300)*100
    
    return render_template(
        'success.html',
        name=name,
        totalMarks=totalMarks,
        percentage=percentage
        
    )
   
if(__name__=="__main__"):
    app.run(debug=True)    