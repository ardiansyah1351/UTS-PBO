import turtle
import time
import random

jeda = 0.1 


layar = turtle.Screen()
layar.title("Game Ular - UTS Python")
layar.bgcolor("black") 
layar.setup(width=600, height=600)
layar.tracer(0)

# dibagian kepala
kepala = turtle.Turtle()
kepala.speed(0)
kepala.shape("square")
kepala.color("green")
kepala.penup() 
kepala.goto(0, 0) 
kepala.arah = "stop"

makanan = turtle.Turtle()
makanan.speed(0)
makanan.shape("circle")
makanan.color("red")
makanan.penup()
makanan.goto(0, 100)

badan_ular = [] 
skor = 0
high_score = 0
teks_skor = turtle.Turtle()
teks_skor.speed(0)
teks_skor.color("white")
teks_skor.penup()
teks_skor.hideturtle()
teks_skor.goto(0, 260)
teks_skor.write("Skor: 0  High Skor: 0", align="center", font=("Courier", 18, "normal"))

def gerak_atas():
    if kepala.arah != "down":
        kepala.arah = "up"

def gerak_bawah():
    if kepala.arah != "up":
        kepala.arah = "down"

def gerak_kiri():
    if kepala.arah != "right":
        kepala.arah = "left"

def gerak_kanan():
    if kepala.arah != "left":
        kepala.arah = "right"

def gerak():
    if kepala.arah == "up":
        kepala.sety(kepala.ycor() + 20)
    if kepala.arah == "down":
        kepala.sety(kepala.ycor() - 20)
    if kepala.arah == "left":
        kepala.setx(kepala.xcor() - 20)
    if kepala.arah == "right":
        kepala.setx(kepala.xcor() + 20)

layar.listen()
layar.onkeypress(gerak_atas, "Up")
layar.onkeypress(gerak_bawah, "Down")
layar.onkeypress(gerak_kiri, "Left")
layar.onkeypress(gerak_kanan, "Right")

layar.onkeypress(gerak_atas, "w")
layar.onkeypress(gerak_bawah, "s")
layar.onkeypress(gerak_kiri, "a")
layar.onkeypress(gerak_kanan, "d")

layar.onkeypress(gerak_atas, "W")
layar.onkeypress(gerak_bawah, "S")
layar.onkeypress(gerak_kiri, "A")
layar.onkeypress(gerak_kanan, "D")

while True:
    layar.update()

    if kepala.xcor()>290 or kepala.xcor()<-290 or kepala.ycor()>290 or kepala.ycor()<-290:
        time.sleep(1)
        kepala.goto(0,0)
        kepala.arah = "stop"

        for bagian in badan_ular:
            bagian.goto(1000, 1000)
        badan_ular.clear()

        skor = 0
        teks_skor.clear()
        teks_skor.write(f"Skor: {skor}  High Skor: {high_score}", align="center", font=("Courier", 18, "normal"))

    if kepala.distance(makanan) < 20:
        x = random.randint(-270, 270)
        y = random.randint(-270, 270)
        makanan.goto(x, y)

        badan_baru = turtle.Turtle()
        badan_baru.speed(0)
        badan_baru.shape("square")
        badan_baru.color("light green") 
        badan_baru.penup()
        badan_ular.append(badan_baru)

        skor += 10
        if skor > high_score:
            high_score = skor
        teks_skor.clear()
        teks_skor.write(f"Skor: {skor}  High Skor: {high_score}", align="center", font=("Courier", 18, "normal"))
    #badan biar ikut kepala
    total_badan = len(badan_ular)
    for index in range(total_badan-1, 0, -1):
        x = badan_ular[index-1].xcor()
        y = badan_ular[index-1].ycor()
        badan_ular[index].goto(x, y)
    if len(badan_ular) > 0:
        x = kepala.xcor()
        y = kepala.ycor()
        badan_ular[0].goto(x, y)
    gerak()

    for bagian in badan_ular:
        if bagian.distance(kepala) < 20:
            time.sleep(1)
            kepala.goto(0,0)
            kepala.arah = "stop"

            for segmen in badan_ular:
                segmen.goto(1000, 1000)
            badan_ular.clear()
            skor = 0
            teks_skor.clear()
            teks_skor.write(f"Skor: {skor}  High Skor: {high_score}", align="center", font=("Courier", 18, "normal"))

    time.sleep(jeda)
