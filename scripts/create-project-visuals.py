"""Create editable SVG portfolio illustrations, not application screenshots."""
from pathlib import Path
from html import escape
import json
ROOT=Path(__file__).resolve().parents[1]
INK='#173f30';GREEN='#277653';MUTED='#687c70';WHITE='#ffffff'
def rect(x,y,w,h,fill=WHITE,r=12,stroke='none'):
 return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}"/>'
def text(x,y,value,size=20,fill=INK,weight=400):
 return f'<text x="{x}" y="{y}" font-family="Arial, Helvetica, sans-serif" font-size="{size}" fill="{fill}" font-weight="{weight}">{escape(value)}</text>'
def line(x,y,x2,y2,color='#cfddd3',width=2):return f'<path d="M{x} {y} L{x2} {y2}" fill="none" stroke="{color}" stroke-width="{width}"/>'
def pill(x,y,label,w=140):return rect(x,y,w,34,'#e7f0e8',17)+text(x+14,y+23,label,14,GREEN)
def frame(title,label,bg='#edf3ed'):
 return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 800" role="img"><title>{escape(title)}</title>',rect(0,0,1200,800,bg,0),text(55,58,title,26,INK,700),text(55,94,label,14,MUTED),text(55,766,'JIABIN WEI  /  PROJECT NOTES',12,MUTED)]
def save(slug,parts,alt,caption):
 parts.append('</svg>');rel=f'images/projects/{slug}/overview.svg';p=ROOT/'public'/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(''.join(parts))
 content=ROOT/f'src/content/projects/{slug}.md';s=content.read_text();
 if '/real-' in s: return  # Preserve captured UI when regenerating concept art.
 front,body=s[4:].split('\n---',1);front='\n'.join(line for line in front.splitlines() if not line.startswith(('cover:', 'gallery:')));front+='\ncover: '+json.dumps(rel)+'\ngallery: '+json.dumps([{'src':rel,'alt':alt,'caption':caption}]);content.write_text('---\n'+front+'\n---'+body)
# Citystory: map and evidence panel.
p=frame('Citystory','UI CONCEPT / Illustrative places and content')
p += [rect(55,130,1090,575,WHITE,16),rect(55,130,1090,58,INK,16),text(80,168,'Citystory',23,'#d6f69a',700),text(855,167,'Explore   /   Stories   /   Saved',15,WHITE),rect(75,207,670,475,'#e7eedf',8)]
for x,y,w,h in [(105,240,130,80),(280,225,110,125),(430,230,130,80),(610,235,100,110),(95,385,140,80),(285,410,110,100),(445,365,130,130),(620,410,90,100),(100,530,140,110),(300,555,170,95),(525,555,170,85)]:p.append(rect(x,y,w,h,'#d0dfc7',4))
p += [line(70,355,740,540,'#fafcf7',23),line(260,200,260,685,'#fafcf7',22),line(590,200,590,685,'#fafcf7',18),rect(100,220,265,45,WHITE,8),text(118,249,'Search places and stories…',16,MUTED)]
for x,y in [(405,380),(185,510),(640,320)]:p += [f'<circle cx="{x}" cy="{y}" r="18" fill="{GREEN}" stroke="white" stroke-width="5"/>',f'<circle cx="{x}" cy="{y}" r="4" fill="white"/>']
p += [rect(775,214,340,180,'#c8d9c3',8),rect(813,267,250,98,'#9cb694',0),rect(843,240,190,125,'#acc4a6',0)]
for x in range(860,1020,38):p.append(rect(x,259,18,27,'#597f66',0))
p += [text(780,428,'A place, many stories',24,INK,700),text(780,461,'Discover the layers of a neighborhood.',16,MUTED),pill(780,483,'Community story',155),text(780,553,'Evidence behind the story',18,INK,700),line(780,570,1100,570),text(780,599,'Sources → Research → Review',16,GREEN),text(780,634,'Contribute a new perspective',16,MUTED)]
save('citystory',p,'Concept interface showing a map beside a place story and its sources.','UI concept based on the documented map, place-story, and review workflows. Illustrative content; not a screenshot of the live app.')
# Novus: mobile discovery flow.
p=frame('Novus','UI CONCEPT / Illustrative discovery content','#e5eee8')
p += [text(70,235,'A little less searching.',37,INK,700),text(70,285,'A little more discovery.',37,GREEN,700),text(70,340,'Your interests set the direction.',21,MUTED),text(70,375,'Radar brings back possibilities.',21,MUTED),pill(70,420,'AI & technology',155),pill(238,420,'Design',100),pill(70,467,'Creative tools',140),text(70,568,'DISCOVER → REVIEW → KEEP',17,GREEN,700),text(70,610,'A concept view of the mobile experience.',16,MUTED)]
p += [rect(650,132,376,585,INK,38),rect(662,144,352,561,'#fbfcf9',29),rect(783,155,110,17,INK,9),text(690,216,'Radar',28,INK,700),text(690,245,'Discover something worth keeping.',14,MUTED),rect(686,270,303,85,'#d6f69a',12),text(703,300,'Your next discovery starts here',16,INK,700),rect(703,315,122,27,INK,13),text(720,334,'Start a scan',13,WHITE),rect(686,372,303,218,WHITE,12,'#d9e4da'),pill(703,389,'CREATIVE TOOLS',160),text(703,452,'A new way to',25,INK,700),text(703,484,'explore an idea',25,INK,700),text(703,518,'Matched to your interests',14,MUTED),text(703,557,'View original source ↗',14,GREEN),rect(686,610,144,41,'#edf1eb',8),text(735,637,'Pass',16,MUTED),rect(845,610,144,41,GREEN,8),text(894,637,'Keep',16,WHITE),text(707,685,'Radar     Community     All Posts',13,MUTED)]
save('novus',p,'Mobile UI concept showing interest-based discovery, a scan action, and Keep or Pass controls.','UI concept based on Novus’s documented mobile Radar flow. The discovery card is illustrative; this is not an app screenshot.')
# Novel: faithful workflow diagram, no invented GUI.
p=frame('Novel workflow','WORKFLOW DIAGRAM / Based on the plugin’s documented stages','#eceee6')
p += [text(70,190,'Creative freedom. Editorial control.',38,INK,700),text(70,232,'A structured path from story materials to a revisable manuscript.',20,MUTED)]
for i,(title,sub,detail) in enumerate([('Develop','Brief · Characters · World','Build the story materials'),('Plan','Plot · Chapter outlines','Approve the direction'),('Write','Context · Chapter prose','Draft with continuity'),('Review','Feedback · Revisions','Refine and preserve')]):
 x=70+i*280;p += [rect(x,300,245,225,WHITE,12),text(x+22,340,f'0{i+1}',16,GREEN,700),text(x+22,389,title,29,INK,700),text(x+22,429,sub,14,MUTED),text(x+22,484,detail,14,MUTED)]
 if i<3:p.append(text(x+251,420,'→',26,GREEN))
p += [rect(70,568,1060,106,INK,12),text(98,608,'A durable memory beneath the creative process',22,'#d6f69a',700),text(98,644,'Structured records  /  Author approvals  /  Revision branches  /  SQLite history',17,WHITE)]
save('novel-workflow',p,'Diagram of Develop, Plan, Write, and Review stages, supported by versioned records and author approvals.','Story development, planning, writing, and review, supported by approval and version history. Workflow diagram.')
# Research: editorial title art, intentionally no charts or invented results.
p=frame('Evolving green premiums','RESEARCH ILLUSTRATION / Not a visualization of study results','#e7eddf')
p += [text(65,205,'Energy efficiency.',46,INK,700),text(65,263,'Housing prices.',46,GREEN,700),text(65,321,'Change over time.',46,INK,700),text(68,389,'London / Land / 2025',19,MUTED)]
for i,(h,c) in enumerate([(170,'#8eaa87'),(250,'#5e8e68'),(210,'#789f76'),(315,'#2f6f4d'),(270,'#4b835b')]):
 x=650+i*88;y=650-h;p += [rect(x,y,77,h,c,0),f'<path d="M{x-5} {y} L{x+38} {y-34} L{x+82} {y} Z" fill="{c}"/>']
 for yy in range(y+25,620,46):
  for xx in [x+15,x+46]:p.append(rect(xx,yy,15,23,'#dbe8c5',1))
p += [line(65,685,1135,685,'#a7bea3',2),text(68,530,'BUILT ENVIRONMENT × DATA SCIENCE',14,GREEN,700),text(68,570,'An inquiry into how the value of',20,MUTED),text(68,603,'energy-efficient homes evolves.',20,MUTED)]
save('green-premiums',p,'Editorial illustration of green-toned houses alongside the research topics energy efficiency, housing prices, and change over time.','Energy efficiency and the built environment. Concept illustration; not a data visualization.')
