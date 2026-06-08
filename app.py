from flask import Flask,request,make_response,render_template
app = Flask(__name__)

@app.route('/')
def home():
      return render_template('index.html')
    
@app.route('/about')
def about():
     return render_template('about.html')

@app.route('/blog')
def blog():
     return render_template('blog.html')

@app.errorhandler(404)
def handle_404_error(error):
     return render_template('error.html'),404
    
if __name__ == '__main__':
    app.run()