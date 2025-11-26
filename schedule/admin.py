from django.contrib import admin
# 
from .models import Event


class EventAdmin(admin.ModelAdmin):
    '''
    
    '''
    #
    list_display=('id','title')
    #
    list_display_links=('id','title')

#
admin.site.register(Event,EventAdmin)