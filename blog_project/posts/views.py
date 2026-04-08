from rest_framework import generics
from rest_framework.throttling import ScopedRateThrottle
from .models import Post
from .serializers import PostSerializer
from .throttles import TenSecondPostThrottle  

class PostListView(generics.ListAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    throttle_scope = 'post_list'
    throttle_classes = [ScopedRateThrottle]


class PostCreateView(generics.CreateAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    throttle_scope = 'post_create'
    throttle_classes = [ScopedRateThrottle, TenSecondPostThrottle]