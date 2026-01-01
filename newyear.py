import cv2
import numpy as np
WIDTH, HEIGHT= 1200,600
FPS=35
DURATION=6
TOTAL_FRAMES=FPS*DURATION
OUTPUT_VIDEO='newyear.mp4'
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
video=cv2.VideoWriter(OUTPUT_VIDEO, fourcc, FPS, (WIDTH, HEIGHT))
mask=np.zeros((HEIGHT, WIDTH), dtype=np.uint8)
font = cv2.FONT_HERSHEY_SIMPLEX
cv2.putText(mask,"2026", (250,400),font, 6, 255, 20, cv2.LINE_AA)
targets=np.column_stack(np.where(mask==255))
np.random.shuffle(targets)
NUM_PARTICLES=min(3000, len(targets))
targets=targets[:NUM_PARTICLES]
particles=np.random.randint(0, high=[HEIGHT, WIDTH], size=(NUM_PARTICLES, 2))
for frame in range(TOTAL_FRAMES):
    img=np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)
    progress=min(frame / (FPS*3), 1)
    for i in range(NUM_PARTICLES):
        particles[i]= (particles[i]*(1-progress) + targets[i]*progress).astype(int)
        y, x = particles[i]
        cv2.circle (img, (x,y),2, (0,0,255),-1)
    if frame>FPS:
        cv2.putText(img,"Happy New Year!", (480,120),
                    cv2.FONT_HERSHEY_DUPLEX, 1.5,(255,215,0),3)
    video.write(img)
video.release()
print( "Video Created: " , OUTPUT_VIDEO)