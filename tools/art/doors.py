import cv2,numpy as np
a=[cv2.imread(f) for f in('shop_food.png','shop_foster.png')]; b=cv2.imread('nursery_bg.png')
cv2.imwrite('doors.png',np.hstack([a[0][:700,1230:],a[1][:700,1230:],b[:,1300:1672][:700]]))
