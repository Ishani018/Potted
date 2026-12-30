import re; from PIL import Image
P='/Users/ishani/Desktop/Projects/potted/'
for f in[f'tab{i}' for i in range(8)]+['bow','book']: Image.open(f'bk/{f}.png').save(P+f'assets/book/{f}.webp',quality=90,method=5)
def ed(f,*rs):
    s=open(P+'src/'+f).read()
    for a,b in rs: assert a in s,(f,a[:70]); s=s.replace(a,b)
    open(P+'src/'+f,'w').write(s)
ed('engine/flowers.js',("  corner: require","  bow: require('../../assets/book/bow.webp'),\n  corner: require"))
ed('components/BookFrame.js',("contents: UI_IMAGES.i_book","contents: BOOK_ART.bow"),("const TAB = { x: 1231, y: 62, w: 100, h: 74, pitch: 79 };","const TAB = { x: 1230, y: 62, w: 116, h: 72, pitch: 79 };"),
 ("size={46 * k} bare />","size={40 * k} bare />"),("style={{ width: 52 * k, height: 50 * k }} resizeMode","style={{ width: 42 * k, height: 40 * k, marginLeft: 8 * kx }} resizeMode"),("? <Portrait customerKey","? <View style={{ marginLeft: 8 * kx }}><Portrait customerKey"),("bare />\n              :","bare /></View>\n              :"))
ed('components/Portrait.js',("borderRadius: bare ? size / 2 : 4","borderRadius: bare ? size / 2 : size * 0.22"),("backgroundColor: '#e8d4a8', borderWidth: 3, borderColor: COLORS.woodEdge","backgroundColor: '#f3dfb2', borderWidth: 3, borderColor: '#fffaf0'"),("import { COLORS } from './Pixel';\n",""),("inside the 3px border","inside the 3px edge"))
s=open(P+'src/components/BookParts.js').read(); a=s.index('export function BookTabs'); b=s.index('// An action button',a)
s=s[:a]+'''export function BookTabs() {
  const book = useBook();
  return <Text style={s.titleTxt} numberOfLines={1}>{book?.info?.title ?? ''}</Text>;
}

'''+s[b:]
c,d=s.split('export const bookStyles'); d=d.replace("textAlign: 'center'","textAlign: 'left'").replace("detail: { alignItems: 'center'","detail: { alignItems: 'flex-start'").replace("fontSize: 20.5, color: '#7a3e1a'","fontSize: 24.5, lineHeight: 28, color: '#7a3e1a'")
d=d.replace("silhouette: { tintColor: '#4a3a28', opacity: 0.4 }","silhouette: { tintColor: '#b99a68', opacity: 0.45 }").replace("fontSize: 11.5","fontSize: 13").replace("fontSize: 19.5, color: INK","fontSize: 23, color: INK").replace("fontSize: 12.5","fontSize: 14").replace("lineHeight: 16","lineHeight: 18").replace("lineHeight: 15","lineHeight: 17").replace("label: { fontFamily: 'Nunito', fontSize: 13","label: { fontFamily: BODY, fontSize: 14")
open(P+'src/components/BookParts.js','w').write(c+'export const bookStyles'+d)
for f in('BookPets','BookPaintings','BookCustomers'):
    s=open(P+f'src/components/{f}.js').read(); s=re.sub(r"\n\s*\{!mine && <Text style=\{b\.tileQ\}>\?</Text>\}",'',s); s=re.sub(r"\n\s*\{!has && <Text style=\{\[b\.tileQ[^\n]*\n",'\n',s); s=re.sub(r"\n\s*<Text style=\{\[b\.tileQ[^\n]*\n",'\n',s)
    s=s.replace("'???'",{'BookPets':"'A friend to find'",'BookPaintings':"'Not collected yet'",'BookCustomers':"'Not met yet'"}[f]).replace("✦ ","").replace("'LIVES IN'","'Lives in'").replace(">LIVES IN<",">Lives in<").replace(">LIKES<",">Likes<").replace('"SAVE"','"Save"').replace("fontFamily: 'Nunito'","fontFamily: BODY").replace("justifyContent: 'center', gap: 6, marginBottom: 4","gap: 6, marginBottom: 4").replace(" · first visit",", first visit").replace("` · ${pet.name}`","`, really ${pet.name}`")
    s=s.replace("borderWidth: 3, borderColor: '#a8703a', borderRadius: 6","borderRadius: 4").replace("backgroundColor: '#e6d6b0', borderColor: '#c9a86a'","backgroundColor: '#efe0ba'").replace("fontSize: 11, lineHeight: 14","fontSize: 13, lineHeight: 16")
    if 'BODY' in s and 'BODY' not in s.split('./BookParts')[0].split('import {')[-1]: s=s.replace("bookStyles as b","bookStyles as b, BODY",1)
    open(P+f'src/components/{f}.js','w').write(s)
s=open(P+'src/components/CareGuide.js').read(); s=s.replace("const BODY = Platform.select({ web: 'Nunito', default: 'Nunito' });","const BODY = Platform.select({ web: 'PottedSerif', default: 'PottedSerif' });").replace("fontFamily: 'Nunito'","fontFamily: BODY")
a=s.index("  const daisy = POTTED_PLANT_IMAGES.daisy ?? [];\n  const stages"); b=s.index("  return (",a); s=s[:a]+"  const stages = ['Seed', 'Bud', 'Bloom', 'Full'];\n"+s[b:]
a=s.index("          {stages.map((s, i) => ("); b=s.index("          ))}\n",a)+len("          ))}\n"); s=s[:a]+'''          {stages.map((label, i) => (
            <View key={label} style={styles.stage}>
              <PlantPic plantKey="daisy" stage={i} w={52} h={62} />
              <Text style={styles.small}>{label}</Text>
            </View>
          ))}
'''+s[b:]
s=s.replace("  const daisy = POTTED_PLANT_IMAGES.daisy ?? [];\n","").replace("<View style={{ opacity: 0.55 }}><Img source={daisy[2]} w={40} h={46} /></View>",'<PlantPic plantKey="daisy" stage={3} w={48} h={56} wilting />').replace("import { POTTED_PLANT_IMAGES, TRADE","import PlantPic from './PlantPic';\nimport { TRADE").replace("justifyContent: 'space-evenly', paddingBottom: 6","paddingTop: 4, paddingBottom: 6").replace("borderWidth: 2, borderColor: '#b8793a', marginBottom","marginBottom").replace("const PET_SHORT","const PET_SHORT")
open(P+'src/components/CareGuide.js','w').write(s)
