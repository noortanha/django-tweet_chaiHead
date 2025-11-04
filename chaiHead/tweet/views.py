from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Tweet
from .forms import TweetForm, UserRegistrationForm
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.forms import UserChangeForm
from django.contrib import messages
from django.contrib.auth.models import User

# sob tweet dekhano.
def tweet_list(request):
    tweets= Tweet.objects.all().order_by('-created_at')
    return render(request, 'tweet_list.html', {'tweets':tweets} )

#tweet banano
@login_required
def create_tweet(request):
    if request.method == 'POST':
        form=TweetForm(request.POST, request.FILES)
        if form.is_valid():
            tweet= form.save(commit=False)
            tweet.user= request.user
            tweet.save()
            return redirect('tweet_list')
    else :
       form= TweetForm()
    return render(request, 'tweet_form.html', {'form':form})

#tweet edit
@login_required
def edit_tweet(request, tweet_id):
    tweets= get_object_or_404(Tweet, pk=tweet_id, user= request.user)
    if request.method=='POST':
        form= TweetForm(request.POST,request.FILES ,instance= tweets)
        if form.is_valid():
            tweets= form.save(commit=False)
            tweets.user= request.user
            tweets.save()
            return redirect("tweet_list")
    else :
       form= TweetForm(instance=tweets)
    return render(request, 'tweet_form.html', {'form':form})


# delete tweet
@login_required
def delete_tweet(request, tweet_id):
    tweet= get_object_or_404(Tweet, pk=tweet_id, user= request.user)
    if request.method== 'POST':
        tweet.delete()
        return redirect('tweet_list')
    return render(request, 'tweet_delete.html', {'tweet': tweet})


#user registration

def register(request):
    if request.method== 'POST':
        form= UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])
            user.save()
            login(request, user)
            return redirect('tweet_list')
    else:
        form= UserRegistrationForm()

    return render(request, 'registration/register.html', {'form': form})

@login_required
def home(request):
    tweets= Tweet.objects.all().order_by('-created_at')
    return render(request, 'home.html', {'tweets':tweets} )


@login_required
def profile(request):
    return render(request, 'profile.html', {'user':request.user})


@login_required
def edit_profile(request):
    if request.method == 'POST':
        form = UserChangeForm(request.POST, instance = request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully')
            return redirect ('profile')
    else:
        form = UserChangeForm(instance=request.user)

    return render(request, 'edit_profile.html', {'form': form})    

@login_required
def my_tweets(request):
    tweets = Tweet.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'my_tweets.html', {'tweets': tweets})


@login_required
def search_users(request):
    query= request.GET.get('q', '')
    users = []
    if query:
        users= User.objects.filter(username__icontains=query)
    return render(request, 'search_users.html', {'users': users, 'query': query})


@login_required
def profile_view(request, username):
    user_profile = get_object_or_404(User, username=username)
    tweets = Tweet.objects.filter(user=user_profile).order_by('-created_at')
    return render(request, 'profile_view.html', {'user_profile': user_profile, 'tweets': tweets})
