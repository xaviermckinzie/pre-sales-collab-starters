from flask import Flask,render_template,request
app=Flask(__name__)
@app.route('/',methods=['GET','POST'])
def i():
 res=None
 if request.method=='POST':
  res=request.form.get('seats')
 return render_template('index.html',res=res)
if __name__=='__main__':app.run(debug=True)
