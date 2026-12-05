import functools
import time

def retry(retry=3, sleep=3, backoff=2):
	def decorator(func):
		@functools.wraps(func)
		def wrapper(*args, **kwargs):
			current_sleep= sleep
			for attempt in range(retry):
				try:
					return func(*args, **kwargs)
				except Exception as e:
					if attempt == retry - 1:
						print("max retry reached!")
						raise e
					print("some issue came retrying!!")
					time.sleep(current_sleep)
					current_sleep *= backoff
		return wrapper
	return decorator