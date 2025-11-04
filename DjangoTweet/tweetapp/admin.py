from django.contrib import admin
from tweetapp.models import Tweet

class TweetAdmin(admin.ModelAdmin):
    fieldsets = [
        ('Message Group',{"fields":["message"]}),
        ('Nickname Group',{"fields":["nickname"]})
    ]


admin.site.register(Tweet,TweetAdmin)
