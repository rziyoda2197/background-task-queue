# Importing required libraries
from celery import Celery
import redis

# Redis settings
redis_host = 'localhost'
redis_port = 6379

# Celery settings
app = Celery('tasks', broker=f'redis://{redis_host}:{redis_port}')

# Redis connection
redis_client = redis.Redis(host=redis_host, port=redis_port)

# Background task queue
@app.task
def add(x, y):
    return x + y

# Example usage
result = add.delay(4, 4)
print(result.id)
```

```python
# Importing required libraries
from celery import Celery
import redis

# Redis settings
redis_host = 'localhost'
redis_port = 6379

# Celery settings
app = Celery('tasks', broker=f'redis://{redis_host}:{redis_port}')

# Redis connection
redis_client = redis.Redis(host=redis_host, port=redis_port)

# Background task queue
@app.task
def multiply(x, y):
    return x * y

# Example usage
result = multiply.delay(4, 4)
print(result.id)
```

```python
# Importing required libraries
from celery import Celery
import redis

# Redis settings
redis_host = 'localhost'
redis_port = 6379

# Celery settings
app = Celery('tasks', broker=f'redis://{redis_host}:{redis_port}')

# Redis connection
redis_client = redis.Redis(host=redis_host, port=redis_port)

# Background task queue
@app.task
def divide(x, y):
    if y == 0:
        raise Exception('Division by zero')
    return x / y

# Example usage
result = divide.delay(4, 4)
print(result.id)
```

```python
# Importing required libraries
from celery import Celery
import redis

# Redis settings
redis_host = 'localhost'
redis_port = 6379

# Celery settings
app = Celery('tasks', broker=f'redis://{redis_host}:{redis_port}')

# Redis connection
redis_client = redis.Redis(host=redis_host, port=redis_port)

# Background task queue
@app.task
def subtract(x, y):
    return x - y

# Example usage
result = subtract.delay(4, 4)
print(result.id)
```

```python
# Importing required libraries
from celery import Celery
import redis

# Redis settings
redis_host = 'localhost'
redis_port = 6379

# Celery settings
app = Celery('tasks', broker=f'redis://{redis_host}:{redis_port}')

# Redis connection
redis_client = redis.Redis(host=redis_host, port=redis_port)

# Background task queue
@app.task
def greet(name):
    return f'Hello, {name}!'

# Example usage
result = greet.delay('John')
print(result.id)
