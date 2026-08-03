from django.conf import settings
import os
import re

def fileMapper():
    path_content = os.listdir(settings.MEDIA_DIR)
    
    content = []
    for item in path_content:
        content.append({
            "full_name": item,
            "name": filenameFormatter(item),
            "thumbnail_path": f"/thumbnail/{item}"
        })
            
    return content

def filenameFormatter(filename):    
    result = re.split(r'Completa\s|1080p\s|720p\s', re.sub(r'\.', ' ', filename))
    
    return result[0].strip()