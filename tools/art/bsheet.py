from PIL import Image
import glob
fs=[f for f in sorted(glob.glob('bt/*.png')) if '/ribbon_' not in f]; S_=Image.new('RGB',(7*230,5*230),(192,150,105))
for i,f in enumerate(fs): im=Image.open(f); im.thumbnail((220,220)); S_.paste(im,((i%7)*230+5,(i//7)*230+5),im)
S_.save('bsheet.png')
