import time

def timer_decorator(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"Функція '{func.__name__}' виконалася за {end_time - start_time:.4f} сек")
        return result
    return wrapper



@timer_decorator
def test_sleep():
    print("Засинаю на 5 секунд...")
    time.sleep(5)
    return "Прокинувся!"


status = test_sleep()
print(status)
