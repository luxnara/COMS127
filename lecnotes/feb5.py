
# Mathew Holman                                    02-02-2026

# Visual functions demo for class!

import py5

# Timing Values
t = 0.0
last_time = 0

def setup():
    py5.size(700,450) #py5.size(width, height) - sets the windows dimensions
    py5.color_mode(py5.HSB, 360, 100, 100,100) # mode, hue range (hue = renk, ton) ,saturation range(doygunluk/canlilik - how pure/instense the color is. Low saturation = grayish/faded, High saturation = vibrant/pure color), brightness range, alpha range (saydamlik/opaklik, )
    #Hues:
    #0-119 is red
    #120-239 is green
    #240-359 is blue
    #then it goes back to red

    #saturation is 'how colorful something is'
    #brightness is 'how light or dark something is'
    #alpha is 'how transparent something is'

    py5.no_stroke()
    py5.background(0,0,10)


def draw():
    global t, last_time 

    #delta time
    current_time= py5.millis()
    dt = (current_time - last_time) / 1000.0
    last_time = current_time
    t = t + dt
    fade_canvas()
    draw_glow_orbs(t)

def fade_canvas():
    py5.fill(0,0,10,10)
    py5.rect(0,0, py5.width, py5.height)

def draw_glow_orbs(time_value):
    for i in range(0,6): # range returns a 'list' of numbers from a start value to the end value (non-inclusive)
        hue = (time_value * 80) % 360 #modulus (%) will keep us in the range if 0 to 359
        x = py5.width * 0.5 + py5.cos(time_value + i) * 350
        y = py5.height * 0.5 + py5.sin(time_value * 1. + i * 2) * 200

        py5.fill(hue, 80, 100, 45)
        py5.circle(x, y, 90)

        py5.fill(hue, 90, 100, 45)
        py5.circle(x, y, 30)



#def main():
   # print("Hello World!")
#if __name__ == "__main__":
    # main()

py5.run_sketch()