
from django.test import TestCase
from django.contrib.auth.models import User
from .models import Tweet 

class TweetModelTest(TestCase):

    def setUp(self):
        self.user1 = User.objects.create_user(
            username='deneme_kullanici', 
            password='parola123'
        )
        self.user2 = User.objects.create_user(
            username='ikinci_nick', 
            password='parola123'
        )

        
        self.tweet1 = Tweet.objects.create(
            username=self.user1,
            message="Bu benim ilk tweetim!"
        )
        
        self.tweet2 = Tweet.objects.create(
            username=self.user2,
            message="Kısa mesaj"
        )


    def test_tweet_creation(self):
        self.assertEqual(Tweet.objects.count(), 2)
        self.assertEqual(self.tweet1.message, "Bu benim ilk tweetim!")
        self.assertEqual(self.tweet1.username.username, 'deneme_kullanici')


    def test_message_max_length(self):
        max_length = self.tweet1._meta.get_field('message').max_length
        self.assertEqual(max_length, 100)
    
    def test_tweet_str_method(self):
        expected_str = f"Tweet nick: {self.user1} message: {self.tweet1.message}"
        self.assertEqual(str(self.tweet1), expected_str)
        expected_str_2 = f"Tweet nick: {self.user2} message: {self.tweet2.message}"
        self.assertEqual(str(self.tweet2), expected_str_2)