"""home rooms -> assets/homes/*.webp + src/engine/homes.js; stands -> kept sizes"""
import json; from PIL import Image; import os
P='/Users/ishani/Desktop/Projects/potted/'; os.makedirs(P+'assets/homes',exist_ok=True)
N={'':'living','b':'bedroom','k':'kitchen','l':'library','t':'bathroom'}
o="""// Made by tools/art/homes.py + whomes.py. The first house and the rooms of the three flats.
// key: '1' is flat 1's living room, '1:bedroom' its bedroom, and so on. back = where the back wall meets the floor, bl / br = the floor's back
// corners, side = where the floor's edge reaches the picture's sides, doors = where each doorway is and, for an open arch, view = how the next room's picture sits behind it (all fractions of the picture).
export const HOME_ROOMS = {
"""
HOME="""  // the first house. block = the stairs, which already stand on part of the floor; wall = the free stretch of wall for pictures
  home: { src: require('../../assets/homes/home.webp'), w: 1366, h: 768, back: 0.71, bl: 0.128, br: 0.872, side: 0.809, block: [0.258, 0.662, 0.77], wall: [0.475, 0.615, 0.53, 0.72], doors: [{ to: 'garden1', x0: 0.1501, y0: 0.2799, x1: 0.2818, y1: 0.7096 }, { to: 'garden3', x0: 0.5037, y0: 0.1732, x1: 0.6032, y1: 0.4753 }, { to: 'garden2', x0: 0.6647, y0: 0.2708, x1: 0.7818, y1: 0.7096 }, { to: 'out', x0: 0.9048, y0: 0.2656, x1: 1.0000, y1: 0.8073 }] },
"""
for k in('1','1b','1k','1t','2','2b','2k','2t','3','3b','3k','3l','3t'):
    try: Image.open(f'rooms/home_{k}.png').convert('RGB').save(P+f'assets/homes/home_{k}.webp',quality=88,method=6)
    except OSError as e: print('KEPT OLD',k,e)
    m=json.load(open(f'rooms/home_{k}.json')); key=k[0]+(':'+N[k[1:]] if k[1:] else '')
    d=', '.join("{ to: '%s', x0: %s, y0: %s, x1: %s, y1: %s%s }"%('garden'+str(int(k[0])+3) if a['to']=='garden' else a['to'],a['x0'],a['y0'],a['x1'],a['y1'],', view: '+str(a['view']) if a.get('view') else '') for a in m['doors'])
    o+=f"  '{key}': {{ src: require('../../assets/homes/home_{k}.webp'), w: {m['w']}, h: {m['h']}, back: {m['back']}, bl: {m['bl']}, br: {m['br']}, side: {m['side']}, doors: [{d}] }},\n"
o+=HOME+"};\nexport const ROOM_NAMES = { living: 'Living room', bedroom: 'Bedroom', kitchen: 'Kitchen', library: 'Library', bathroom: 'Bathroom', out: 'Landing' };\nexport const roomKey = (aptId, room) => (!room || room === 'living' ? `${aptId}` : `${aptId}:${room}`);\n"
open(P+'src/engine/homes.js','w').write(o)
