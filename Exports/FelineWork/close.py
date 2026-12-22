# close.py -- cat.glb out.png yaw height zoom : one close view, lit as strip.py
import bpy,sys,math,numpy as np
src=open("strip.py").read().split("for a in (0,40,90,215):")[0]; a=sys.argv; g,out,yaw,hy,zm=a[-5:]; sys.argv=a[:-5]+[g,out]; exec(src)
from mathutils import Vector as V
r=math.radians(float(yaw)); d=V((math.sin(r),-math.cos(r),.06)).normalized(); t=mid.copy(); t[2]=P[:,2].min()+np.ptp(P[:,2])*float(hy); t[1]=P[:,1].min()+np.ptp(P[:,1])*.22; o.location=V(t)+d*8; o.rotation_euler=(-d).to_track_quat("-Z","Y").to_euler(); l.rotation_euler=(-(d+V((d.y*.5,-d.x*.5,1.0)))).to_track_quat("-Z","Y").to_euler(); c.ortho_scale=size/float(zm); sc.render.resolution_x=sc.render.resolution_y=900; sc.render.filepath=out; bpy.ops.render.render(write_still=True)
