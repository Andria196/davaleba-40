from rest_framework.throttling import SimpleRateThrottle
from rest_framework.exceptions import Throttled

class TenSecondPostThrottle(SimpleRateThrottle):
    scope = 'ten_second_post'

    def get_cache_key(self, request, view):
        if request.method != 'POST' or not request.user.is_authenticated:
            return None
        return f'ten_second_post_{request.user.pk}'

    def wait(self):
        return super().wait()

    def throttle_failure(self):
        raise Throttled(detail="u can do only one post otherwise wait!")

class TenSecondPostThrottle(SimpleRateThrottle):
    scope = 'ten_second_post'

    def get_cache_key(self, request, view):
        if request.method != 'POST':
            return None  
        if not request.user.is_authenticated:
            return None
        return f'ten_second_post_{request.user.pk}'