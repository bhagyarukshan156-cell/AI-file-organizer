import os
import shutil
import csv
from subprocess import check_output

from watchdog.observers import Observer
from watchdog.events import PatternMatchingEventHandler, DirCreatedEvent, FileCreatedEvent, DirMovedEvent, \
    FileMovedEvent
import time

def move_files(src,dst_folder):
    os.makedirs(dst_folder,exist_ok=True)
    filename=os.path.basename(src)
    dest=os.path.join(dst_folder,filename)

    if os.path.exists(dest):
        name,ext=os.path.splitext(filename)
        count=1
        while os.path.exists(dest):
            dest=os.path.join(dst_folder,f"{name} ({count}){ext}")
            count+=1
            time.sleep(1)
    for _ in range(60):
        try:
            shutil.move(src,dest)
            return
        except (PermissionError,FileNotFoundError,OSError):
            time.sleep(1)


DESKTOP=os.path.join(os.path.expanduser("~"),"Desktop")
class Handler(PatternMatchingEventHandler):
    def __init__(self):
        super().__init__(patterns=["*.jpg","*.png","*.gif","*.mp4","*.mkv","*.mp3","*.wav","*.pdf","*.docx","*.txt","*.zip","*.rar"],
                       ignore_patterns=["*.tmp","*.log"],
                       ignore_directories=True,
                         case_sensitive=False)

    def on_created(self, event):
        print(f"created fires src={event.src_path}")
        if event.src_path.lower().endswith('.jpg') or event.src_path.lower().endswith('.png') or event.src_path.lower().endswith('.gif'):
            path = os.path.join(DESKTOP,"Images")
            if os.path.exists(path) and os.path.isdir(path):
                move_files(event.src_path, path)
            else:
                os.makedirs(path)
                move_files(event.src_path, path)


        elif event.src_path.lower().endswith('.mp4') or event.src_path.lower().endswith('.mkv'):
            path = os.path.join(DESKTOP,"Films")
            if os.path.exists(path) and os.path.isdir(path):
                move_files(event.src_path, path)
            else:
                os.makedirs(path)
                move_files(event.src_path, path)


        elif event.src_path.lower().endswith('.mp3') or event.src_path.lower().endswith('.wav'):
            path = os.path.join(DESKTOP,"Music")
            if os.path.exists(path) and os.path.isdir(path):
                move_files(event.src_path, path)
            else:
                os.makedirs(path)
                move_files(event.src_path, path)


        elif event.src_path.lower().endswith('.pdf') or event.src_path.lower().endswith('.docx') or event.src_path.lower().endswith('.txt'):
            path = os.path.join(DESKTOP,"Documents")
            if os.path.exists(path) and os.path.isdir(path):
                move_files(event.src_path, path)
            else:
                os.makedirs(path)
                move_files(event.src_path, path)

        elif event.src_path.lower().endswith('.zip') or event.src_path.lower().endswith('.rar'):
            path = os.path.join(DESKTOP,"Zips")
            if os.path.exists(path) and os.path.isdir(path):
                move_files(event.src_path, path)
            else:
                os.makedirs(path)
                move_files(event.src_path, path)



    def on_moved(self, event):
        print(f"moved fires src={event.dest_path}")
        if event.dest_path.lower().endswith('.jpg') or event.dest_path.lower().endswith('.png') or event.dest_path.lower().endswith('.gif'):
            path = os.path.join(DESKTOP,"Images")
            if os.path.exists(path) and os.path.isdir(path):
                move_files(event.dest_path, path)
            else:
                os.makedirs(path)
                move_files(event.dest_path, path)


        elif event.dest_path.lower().endswith('.mp4') or event.dest_path.lower().endswith('.mkv'):
            path =os.path.join(DESKTOP,"Films")
            if os.path.exists(path) and os.path.isdir(path):
                move_files(event.dest_path, path)
            else:
                os.makedirs(path)
                move_files(event.dest_path, path)


        elif event.dest_path.lower().endswith('.mp3') or event.dest_path.lower().endswith('.wav'):
            path = os.path.join(DESKTOP,"Music")
            if os.path.exists(path) and os.path.isdir(path):
                move_files(event.dest_path, path)
            else:
                os.makedirs(path)
                move_files(event.dest_path, path)


        elif event.dest_path.lower().endswith('.pdf') or event.dest_path.lower().endswith('.docx') or event.dest_path.lower().endswith('.txt'):
            path = os.path.join(DESKTOP,"Documents")
            if os.path.exists(path) and os.path.isdir(path):
                move_files(event.dest_path, path)
            else:
                os.makedirs(path)
                move_files(event.dest_path, path)


        elif event.dest_path.lower().endswith('.zip') or event.dest_path.lower().endswith('.rar'):
            path = os.path.join(DESKTOP,"Zips")
            if os.path.exists(path) and os.path.isdir(path):
                move_files(event.dest_path, path)
            else:
                os.makedirs(path)
                move_files(event.dest_path, path)


maxi=Observer()
maxi.schedule(Handler(),path=r"C:\Users\Rukshan\Desktop",recursive=False)
maxi.start()
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    maxi.stop()

maxi.join()
