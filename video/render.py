import subprocess,sys,os,imageio_ffmpeg
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
def encode(src,out):
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-loglevel','error','-y','-framerate','24','-i',src,*(['-i','pulse.wav','-c:a','aac'] if out=='noise-fest.mp4' else []),'-vf','scale=1280:720','-pix_fmt','yuv420p','-crf','16','-movflags','+faststart',out],check=True)
subprocess.run([sys.executable,'music.py'],check=True)
if '--refresh' in sys.argv or not Path('canvas.mp4').exists():
    subprocess.run([sys.executable,'capture.py'],check=True)
if '--encode' in sys.argv or '--refresh' in sys.argv or not Path('canvas.mp4').exists():
    encode('frames/%04d.jpg','canvas.mp4')
subprocess.run([r'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe','-b','--python-exit-code','1','-P','edit.py'],check=True)
encode('output/%04d.png','noise-fest.mp4')


