from django.shortcuts import render
from django.http import HttpResponse, FileResponse, Http404
from django.conf import settings
from .tools.file_proccess import fileMapper
from .tools.thumbCreator import create_thumb
from pathlib import Path
import os
import re
import mimetypes

def index(request):
    return render(request, 'index.html')

def configuracoes(request):
    return render(request, 'configuracoes.html')

def explorar(request):
    return render(request, 'explorer.html', {'content': fileMapper()})

def thumbnail(request, filename):    
    path = re.sub(r"\\\\", r"\\", f"{settings.MEDIA_DIR}\{filename}\\")
    content_list = os.listdir(path)    
    thumb_files = [item for item in content_list if (os.path.isfile(re.sub(r"\\\\", r"\\", f"{path}\\{item}")) and item.endswith('.jpg'))]
        
    thumb = re.sub(r"\\\\", r"\\", f"{settings.MEDIA_DIR}\{filename}\{thumb_files[0]}") if thumb_files else None
    
    if thumb is None:
        create_thumb(path)
        
    content_type, _ = mimetypes.guess_type(thumb)
    with open(thumb, 'rb') as file:
        content = file.read()

    return HttpResponse(content, content_type=content_type or 'application/octet-stream')

def image(request, filename):    
    svg_path = os.path.join(settings.STATIC_DIR, 'img', filename)
    
    content_type, _ = mimetypes.guess_type(svg_path)
    with open(svg_path, 'rb') as file:
        content = file.read()
    
    return HttpResponse(content, content_type=content_type or 'application/octet-stream')

def list_files(request, path_name):
    path = re.sub(r"\\\\", r"\\", f"{settings.MEDIA_DIR}\{path_name}\\")
    content_list = os.listdir(path)
    path_items = [item for item in content_list if (item.endswith(".mkv") or item.endswith(".mp4"))]
    
    return render(request, 'list.html', {"items": path_items, "path_name": path_name})

def player(request, path, filename):    
    return render(request, "player.html", {
        "path": path,
        "filename": filename
    })
    
def stream(request, path_name, file_name):
    path = re.sub(r"\\\\", r"\\", f"{settings.MEDIA_DIR}\{path_name}\{file_name}")
    print(os.path.isfile(path))
    
    if not os.path.exists(path):
        raise Http404()

    file_size = os.path.getsize(path)
    range_header = request.headers.get("Range")

    content_type = "video/mp4"

    if file_name.lower().endswith(".mkv"):
        content_type = "video/x-matroska"

    if range_header:
        range_match = re.match(r"bytes=(\d+)-(\d*)", range_header)

        if range_match:
            start = int(range_match.group(1))
            end = range_match.group(2)

            if end:
                end = int(end)
            else:
                end = file_size - 1

            length = end - start + 1

            with open(path, "rb") as f:
                f.seek(start)
                data = f.read(length)

            response = HttpResponse(
                data,
                status=206,
                content_type=content_type
            )

            response["Content-Range"] = (
                f"bytes {start}-{end}/{file_size}"
            )
            response["Accept-Ranges"] = "bytes"
            response["Content-Length"] = str(length)

            return response

    with open(path, "rb") as f:
        response = HttpResponse(
            f.read(),
            content_type=content_type
        )

    response["Content-Length"] = str(file_size)
    response["Accept-Ranges"] = "bytes"            
    
    return response