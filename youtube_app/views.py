from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Video, Comment, Channel

def home(request):
    videos = Video.objects.all()
    return render(request, 'youtube_app/home.html', {'videos': videos})

def video_detail(request, video_id):
    video = get_object_or_404(Video, id=video_id)
    comments = Comment.objects.filter(video=video)
    if request.method == 'POST':
        if 'like' in request.POST:
            video.likes.add(request.user)
        elif 'dislike' in request.POST:
            video.dislikes.add(request.user)
        elif 'comment' in request.POST:
            text = request.POST['text']
            Comment.objects.create(video=video, user=request.user, text=text)
    return render(request, 'youtube_app/video_detail.html', {'video': video, 'comments': comments})

def subscribe(request, channel_id):
    channel = get_object_or_404(Channel, id=channel_id)
    if request.user in channel.subscribers.all():
        channel.subscribers.remove(request.user)
    else:
        channel.subscribers.add(request.user)
    return redirect('home')
@login_required
def upload_video(request):
    if request.method == 'POST':
        title = request.POST['title']
        video_file = request.FILES['video_file']
        video = Video.objects.create(title=title, video_file=video_file, uploader=request.user)
        return redirect('video_detail', video_id=video.id)
    return render(request, 'youtube_app/upload.html')