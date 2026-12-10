
from flask import Flask, render_template
import redis

app = Flask(__name__)

# Connect to Redis
r = redis.Redis(host='redis', port=6379, db=0)

# Check Redis connection
print("Redis connected:", r.ping())


# Homepage route
@app.route('/')
def home():
    visits = r.incr('visits')
    return render_template('index.html', visits=visits)


# Visit counter route
@app.route('/count')
def count():
    visits = r.incr('visits')
    return f"This page has been visited {visits} times."


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5003, debug=True)



