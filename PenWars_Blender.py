import math,json
room=[]
pen=[]
colors=['#157aff','#ff453b','#0ab47c','#ffac06','#995cff','#ef3d99','#02bacc','#a47b54']
def box(name,col,x,y,z,w,d,h):
 room.append([name,col,x,y,z,w,d,h])
for i in range(-4,5):
 for j in range(-2,3):
  box('Terrazzo', '#fff3d8' if i==j==0 else ['#d9cbb6','#e4d7c4'][(i+j)%2],6*i,6*j,-.07,5.96,5.96,.14)
box('Grout','#685e56',0,0,-.16,55,33,.14)
for s in [-1,1]:
 for a in [0,1]:
  box('Boundary','#183f46',3*s*a,3*s*(1-a),.004,6.06 if not a else .065,.065 if not a else 6.06,.008)
  for t in [-1,1]:
   box('Corner','#fb803c',s*(2.71+.19*a),t*(2.9-.19*a),.011,.44 if not a else .06,.06 if not a else .44,.01)
for y in [-4,1,6,10]:
 for x in [-10,-5.65,0,5.65,10]:
  if x==0 and y<6:continue
  metal='#354f56'
  for s in [-1,1]:
   for t in [-1,1]:
    box('Desk leg',metal,x+s*1.35,y+t*.71,1.4,.095,.095,2.8)
    box('Foot','#172f35',x+s*1.35,y+t*.71,.09,.14,.14,.17)
    box('Chair leg',metal,x+s*.75,y-1.65+t*.57,.84,.09,.09,1.68)
   box('Frame',metal,x+s*.75,y-2.22,2.34,.09,.09,1.48)
  box('Seat','#208c8b',x,y-1.65,1.67,1.75,1.42,.14)
  box('Backrest','#23898b',x,y-2.26,2.78,1.81,.15,.68)
  box('Shelf','#986341',x,y+.12,2.48,3.1,1.55,.11)
  box('Trim','#97512a',x,y,2.77,3.4,1.96,.21)
  box('Desktop','#edac63',x,y,2.89,3.42,1.98,.08)
  box('Workbook',colors[int(x+y)%8],x+.63,y,2.99,1,1.42,.11)
  box('Paper','#fff8e0',x+.63,y,3.05,.96,1.36,.02)
  for k in range(5):box('Rule','#81b3c7',x+.63,y+.34-k*.14,3.065,.78,.015,.005)
box('Plaster','#f8e4bc',0,12,5,38,.2,10)
box('Wainscot','#70a6a0',0,11.85,1.9,38,.12,3.8)
box('Chalk rail','#b5814c',0,11.7,5.55,12,.23,4.85)
box('Board','#164841',0,11.55,5.55,11.7,.1,4.56)
box('Tray','#d9b682',0,11.35,3.23,12,.5,.13)
for i in range(4):
 box('Chalk','#ffffff',3+i*.42,11.2,3.36,.32,.07,.07)
for s in [-1,1]:
 for j,c in enumerate(colors[:3]):
  box('Poster','#fffbde',s*(7+j*1.7),11.7,5.7,1.4,.05,2.2)
  box('Print',c,s*(7+j*1.7),11.66,5.9,1.14,.05,1.38)
 for y in range(-8,12,4):
  box('Window','#baecff',s*13,y,5,.25,4,10)
  box('Mullion','#fff3d8',s*12.8,y,5,.3,.16,10)
 box('Sill','#fff3d8',s*12.8,0,3,.4,26,.25)
for a,b,r,R,c in [(-.88,-.79,.055,.055,'dark'),(-.79,-.65,.092,.092,'ink'),(-.65,-.59,.095,.095,'silver'),(-.59,.27,.089,.089,'ink'),(.27,.31,.092,.092,'silver'),(.31,.62,.092,.083,'dark'),(.62,.815,.083,.018,'silver'),(.815,.86,.018,.012,'dark')]:
 pen.append([a,b,r,R,c])
for i in range(5):pen.append([.33+i*.056,.343+i*.056,.094,.094,'ink'])
poses=[[0,-3,90],[0,3,-90],[-3,0,0],[3,0,180],[-3,-3,45],[3,3,-135],[3,-3,135],[-3,3,-45]]
data=dict(room=room,pen=pen,colors=colors,poses=poses)


# In Blender's Scripting workspace, open this script and press Run Script.
# Creates a new scene. Save As to keep a .blend copy.
import bpy
from mathutils import Vector
scene=bpy.data.scenes.new('Pen Wars | Room 08')
if bpy.context.window:
 bpy.context.window.scene=scene
scene.world=bpy.data.worlds.new('Afternoon')
scene.world.color=(.44,.52,.65)
scene.render.resolution_x=1920
scene.render.resolution_y=1080
scene.render.resolution_percentage=100
scene.view_settings.view_transform='Standard'
materials={}
def material(c):
 if c not in materials:
  mat=bpy.data.materials.new('PW '+c)
  mat.diffuse_color=tuple((int(c[i:i+2],16)/255)**2.2 for i in (1,3,5))+(1,)
  mat.roughness=.45
  materials[c]=mat
 return materials[c]
def obj(name,dat,pos,parent=None):
 o=bpy.data.objects.new(name,dat)
 scene.collection.objects.link(o)
 o.parent=parent
 o.location=pos
 return o
def mesh(name,c,v,f,pos,parent):
 m=bpy.data.meshes.new(name)
 m.from_pydata(v,[],f)
 m.update()
 m.materials.append(material(c))
 return obj(name,m,pos,parent)
def cube(name,c,x,y,z,w,d,h,parent=None):
 v=[((w if i&1 else -w)/2,(d if i&2 else -d)/2,(h if i&4 else -h)/2) for i in range(8)]
 o=mesh(name,c,v,[(2,3,1,0),(4,5,7,6),(0,1,5,4),(6,7,3,2),(4,6,2,0),(1,3,7,5)],(x,y,z),parent)
 if min(w,h,d)>.06:
  bevel=o.modifiers.new('Rounded edges','BEVEL')
  bevel.width=.018
  bevel.segments=3
for part in room:cube(*part)
for i,(x,y,angle) in enumerate(poses):
 pivot=obj('Player %d | move this pen'%(i+1),None,(x,y,0))
 pivot.empty_display_size=.22
 pivot.rotation_euler[2]=math.radians(angle)
 for a,b,r,R,k in pen:
  v=[(u,t*math.cos(j*math.pi/16),.112+t*math.sin(j*math.pi/16)) for u,t in [(a,r),(b,R)] for j in range(32)]
  faces=[(j,(j+1)%32,32+(j+1)%32,32+j) for j in range(32)]
  faces.extend([tuple(reversed(range(32))),tuple(range(32,64))])
  mesh(k,dict(ink=colors[i],silver='#d2dce0',dark='#233449')[k],v,faces,(0,0,0),pivot)
 cube('Clip','#eef5fa',-.41,0,.215,.46,.042,.028,pivot)
 cube('Band','#354655',-.623,0,.2,.05,.05,.05,pivot)
letters=bpy.data.curves.new('Chalk lettering','FONT')
letters.body='PEN WARS'
letters.align_x='CENTER'
letters.size=1.16
letters.materials.append(material('#fffbdf'))
obj('Room 08',letters,(0,11.45,5.4)).rotation_euler[0]=math.pi/2
def aim(o,target):
 o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
for pos,power in [((-6,-2,9),1200),((6,4,9),720)]:
 light=bpy.data.lights.new('Daylight','AREA')
 light.energy=power
 light.size=7
 aim(obj('Soft light',light,pos),(0,0,0))
for name,pos,lens,target in [('Arena',(0,-7.5,16.4),36,(0,0,0)),('Classroom',(0,-10,5.2),29,(0,1,1.6))]:
 cam=bpy.data.cameras.new(name)
 cam.lens=lens
 camera=obj(name,cam,pos)
 aim(camera,target)
 if name=='Arena':scene.camera=camera
if bpy.context.screen:
 for area in bpy.context.screen.areas:
  if area.type=='VIEW_3D':
   area.spaces.active.region_3d.view_perspective='CAMERA'
   area.spaces.active.shading.color_type='MATERIAL'
   area.spaces.active.overlay.show_overlays=False
