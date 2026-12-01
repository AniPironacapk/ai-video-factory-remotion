import json,subprocess,sys
p=sys.argv[1]
d=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',p]))
v=next(s for s in d['streams'] if s['codec_type']=='video')
a=next(s for s in d['streams'] if s['codec_type']=='audio')
assert (v['width'],v['height'])==(1080,1920)
assert v['codec_name']=='h264'
assert a['codec_name']=='aac'
assert v['avg_frame_rate']=='30/1'
assert float(d['format']['duration'])>0
subprocess.run(['ffmpeg','-v','error','-xerror','-i',p,'-f','null','-'],check=True)
print('Video verified:',p)
