"""Generate shared vector die silhouettes over shared AI-generated watercolor textures.

This script authors SVG geometry and a shared SVG sprite. It never edits the
source watercolor image. Keep numbers outside the art so faces/ratings can vary.
"""
from pathlib import Path
import json, base64
ROOT=Path(__file__).resolve().parents[1]
ASSETS=ROOT/'assets/dice'
# One ink per die. Dark-pigment master uses light ink; a future light-pigment
# version can assign dark ink without altering the geometry.
LIGHT_INK="#fffdfb"
DARK_INK="#18181b"
LINE_INK={s:LIGHT_INK for s in (2,4,6,8,10,12,20)}
# Accurate front-facing polyhedral projections with deliberately clear, strong ink lines.
# (dark pigment, highlight pigment, outer path, facets, label center, paint rotation, texture)
DICE={
 2:("#9B5D07","#FED36B","M50 13 A37 37 0 1 1 49.99 13 Z","M50 20 A30 30 0 1 1 49.99 20 Z",50,50,0,"round"),
 4:("#9E1930","#FC8A80","M50 17 L13 80 L87 80 Z","M50 17 L50 60 L13 80 M50 60 L87 80",50,59,0,"triangle"),
 6:("#9C1A68","#FF83CD","M50 13 L83 32 L83 70 L50 89 L17 70 L17 32 Z","M17 32 L50 51 L83 32 M50 51 V89",50,51,-11,"round"),
 8:("#56138E","#CA91F5","M50 12 L84 31 L84 70 L50 89 L16 70 L16 31 Z","M50 12 L16 70 H84 Z",50,51,16,"round"),
 10:("#0643B6","#76BCF9","M50 11 L89 50 L50 89 L11 50 Z","M50 11 L29 46 L50 58 L71 46 Z M11 50 L29 46 M71 46 L89 50 M50 58 V89",50,50,0,"diamond"),
 12:("#00615E","#54E1CA","M50 11 L73 19 L88 39 L88 62 L73 81 L50 89 L27 81 L12 62 L12 39 L27 19 Z","M50 25 L74 42 L65 69 H35 L26 42 Z M50 11 V25 M88 39 L74 42 M73 81 L65 69 M27 81 L35 69 M12 39 L26 42",50,49,35,"round"),
 20:("#073D65","#56C5EF","M50 11 L85 31 L85 69 L50 89 L15 69 L15 31 Z","M50 11 V27 M15 31 L50 27 L85 31 M50 27 L30 63 H70 Z M15 31 L30 63 L15 69 M85 31 L70 63 L85 69 M30 63 L50 89 L70 63",50,51,-5,"round"),
}
# Map the intact watercolor's blue-pigment concentration to a richer hue
# through a non-destructive SVG display filter while preserving its alpha.
def matrix(low,high,texture):
    lo=[int(low[i:i+2],16)/255 for i in (1,3,5)]
    hi=[int(high[i:i+2],16)/255 for i in (1,3,5)]
    red,green=(.35,.65) if texture in ('triangle','diamond') else (.9,.1)
    return ' '.join(f'{v:.6f}' for a,b in zip(lo,hi) for v in (1.36*(b-a)*red,1.36*(b-a)*green,0,0,a))+' 0 0 0 1 0'
textures={"round":"watercolor-pigment.png","triangle":"watercolor-triangle.png","diamond":"watercolor-diamond.png"}
defs=[]
for kind,name in textures.items():
    texture=base64.b64encode((ASSETS/"web"/name).read_bytes()).decode()
    defs.append(f'<image id="st-watercolor-{kind}" x="2" y="2" width="96" height="96" xlink:href="data:image/png;base64,{texture}"/>')
items={}
for sides,(color,highlight,shape,facets,x,y,angle,texture) in DICE.items():
    ink=LINE_INK[sides]
    fid=f'st-die-pigment-{sides}'
    sid=f'st-die-art-{sides}'
    defs.append(f'<filter id="{fid}" x="-15%" y="-15%" width="130%" height="130%" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{matrix(color,highlight,texture)}"/></filter>')
    defs.append(f'''<symbol id="{sid}" viewBox="0 0 100 100">
      <use href="#st-watercolor-{texture}" xlink:href="#st-watercolor-{texture}" transform="rotate({angle} 50 50)" filter="url(#{fid})" opacity=".96"/>
      <g transform="translate(50 50) scale(.91) translate(-50 -50)">
      <path d="{shape}" fill="none" stroke="{ink}" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>
      <path d="{facets}" fill="none" stroke="{ink}" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round"/>
      </g>
    </symbol>''')
    items[f'd{sides}']={"sides":sides,"asset":"assets/dice/dice-sprite.svg","symbol":sid,"accent":color,"highlight":highlight,"line_ink":ink,"paint_shape":texture,"label_center":[round(50+(x-50)*.91,2),round(50+(y-50)*.91,2)],"paint_rotation":angle,"paint_source":"assets/dice/"+textures[texture],"web_texture":"assets/dice/web/"+textures[texture]}
sprite='<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" id="st-dice-sprite" aria-hidden="true" width="0" height="0" style="position:absolute;pointer-events:none;overflow:hidden"><defs>'+''.join(defs)+'</defs></svg>'
(ASSETS/'dice-sprite.svg').write_text(sprite+'\n')
(ASSETS/'registry.json').write_text(json.dumps(items,indent=2)+'\n')
# Original standalone wash-style SVGs are superseded by the shared sprite.
for sides in DICE:
    p=ASSETS/f'd{sides}.svg'
    if p.exists(): p.unlink()
# Review sheet is composed from the SAME symbols (not separate generative dice art).
# Output SVG is rendered to PNG separately in Inkscape, not via raster edits.
width=1340; height=480
sheet=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{width}" height="{height}" viewBox="0 0 {width} {height}"><defs>{"".join(defs)}</defs><rect width="100%" height="100%" fill="#fffdf9"/>']
sheet.append('<text x="42" y="52" font-size="26" font-family="sans-serif" font-weight="700" fill="#18181B">Division 12 · Watercolor dice</text>')
sheet.append('<text x="42" y="78" font-size="14" font-family="sans-serif" fill="#63666b">Unnumbered master artwork · unified light ink · independent face labels</text>')
for index,sides in enumerate((20,12,10,8,6,4,2)):
    item=items[f'd{sides}']; start=31+index*184; size=172
    for row,sy in enumerate((104,294)):
        sheet.append(f'<use href="#{item["symbol"]}" xlink:href="#{item["symbol"]}" x="{start}" y="{sy}" width="{size}" height="{size}"/>')
        if row==1:
            x,y=item['label_center'];tx=start+x*size/100;ty=sy+y*size/100
            sheet.append(f'<text x="{tx}" y="{ty}" text-anchor="middle" dominant-baseline="central" font-family="sans-serif" font-size="52" font-weight="800" fill="#fffdfb" stroke="#18181B" stroke-opacity=".85" stroke-width="4" paint-order="stroke">{sides}</text>')
        if row==1:
            sheet.append(f'<text x="{start+size/2}" y="{sy+size+8}" text-anchor="middle" font-family="sans-serif" font-size="13" fill="#63666b">d{sides}</text>')
sheet.append('</svg>')
(ROOT/'dice-review.svg').write_text(''.join(sheet))
