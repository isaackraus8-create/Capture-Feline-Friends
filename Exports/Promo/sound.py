# game sound of a take: blender -b -P sound.py -- <take>=<capture number> ...   -> rec/snd/<take>.npz and small brightness frames to sync by
import bpy,sys,os,glob,aud,numpy as np
D=os.path.dirname(os.path.abspath(__file__)); C=os.path.expandvars(r"%LOCALAPPDATA%\Roblox\tmp-capture-storage\mcp")
for a in sys.argv[sys.argv.index("--")+1:]:
    k,n=a.split("="); f=glob.glob(C+"/*/wob-41776001"+n+".mp4")[0]
    q=aud.Sound(f); x=q.data(); np.savez(D+"/rec/snd/"+k+".npz",x=x.astype(np.float32),rate=q.specs[0])
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; r=sc.render; r.fps=60; r.resolution_x,r.resolution_y,r.resolution_percentage=64,36,100; sc.view_settings.view_transform="Standard"
    s=sc.sequence_editor_create().strips.new_movie("m",f,1,1,fit_method="STRETCH"); fps=s.fps; n0=s.frame_final_duration; sc.frame_end=n0; r.image_settings.file_format="PNG"; d=D+"/rec/snd/"+k; os.makedirs(d,exist_ok=True); r.filepath=d+"/"; bpy.ops.render.render(animation=True); open(d+"/fps.txt","w").write(str(fps)); print("SND",k,fps,n0)
