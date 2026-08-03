import subprocess
import os

def create_thumb(path):
    files = [f for f in os.listdir(path) if f.lower().endswith((".mp4", ".mkv"))]
    
    if files:
            first_file = files[0]
            
            thumbnail_name = os.path.splitext(first_file)[0] + ".jpg"
            thumbnail_path = os.path.join(path, thumbnail_name)
            
            if os.path.exists(thumbnail_path):                
                thumbnail = f"{path}/{thumbnail_name}"
            else:
                subprocess.run([
                    "ffmpeg",
                    "-ss", "00:01:00",
                    "-i", os.path.join(path, first_file),
                    "-frames:v", "1",
                    "-q:v", "2",
                    thumbnail_path
                ])                
                thumbnail = f"{path}/{thumbnail_name}"
                            
            return True
    else:
        return False