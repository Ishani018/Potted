import cv2,glob,os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from calm import calm
S='/private/tmp/claude-501/s/121676348360/scratchpad/'; P='/Users/ishani/Desktop/Projects/potted/'
for f in sorted(glob.glob(S+'bk/night/homes/home*.webp')):
    n=os.path.basename(f); im=cv2.imread(f,-1); k=.5 if im.shape[1]/im.shape[0]>2.2 else .5
    out=calm(im,k_floor=.34,k_wall=.55 if n!='home.webp' else .5,light=.9); cv2.imwrite(P+'assets/homes/'+n,out,[cv2.IMWRITE_WEBP_QUALITY,92]); print(n,im.shape)
