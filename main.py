#!/usr/bin/env pybricks-micropython
from pybricks.hubs import EV3Brick
from pybricks.ev3devices import (Motor, TouchSensor, ColorSensor,
                                 InfraredSensor, UltrasonicSensor, GyroSensor)
from pybricks.parameters import Port, Stop, Direction, Button, Color
from pybricks.tools import wait, StopWatch, DataLog
from pybricks.robotics import DriveBase
from pybricks.media.ev3dev import SoundFile, ImageFile


ev3 = EV3Brick()
lmotor = Motor(Port.B)
rmotor = Motor(Port.D)
control = DriveBase(lmotor, rmotor, 50, 150)
gates = Motor(Port.C)
touch = TouchSensor(Port.S3)
sonic = UltrasonicSensor(Port.S4)
color = ColorSensor(Port.S1)
color.color()
gyros = GyroSensor(Port.S2)
gyros.reset_angle(0)
while True:
    wait(100)
    if gyros.angle() != 0: gyros.reset_angle(0); print("Reset")
    else: break

def s1(): gates.run(180) #gates.run_angle(180, 90)   # Otevřít sonic, zavřít push
def s2(): gates.run(-180)#gates.run_angle(180, -105) # Otevřít push, zavřít sonic

def brake():
    lmotor.brake()
    rmotor.brake()

def stop():
    lmotor.stop()
    rmotor.stop()

def turn(angle):
    start = gyros.angle()
    lmotor.run(360)
    if angle > 0:
        lmotor.run(360)
        rmotor.run(-360)
        while gyros.angle() - start < angle: pass
    else:
        lmotor.run(-360)
        rmotor.run(360)
        while gyros.angle() - start > angle: pass
    lmotor.stop()
    rmotor.stop()

def straight(distance):
    lmotor.run(360 if distance > 0 else -360)
    rmotor.run(360 if distance > 0 else -360)
    if abs(distance) != 10000:
        wait(1000*(abs(distance)/12.5))
        brake()

def sideline():
    straight(40)
    turn(20)
    straight(-45)
    turn(20)
    straight(-5)
    turn(20)
    straight(-10000)
    while not touch.pressed():
        pass
    stop()
    s1()
    straight(10000)
    wait(1000)
    while sonic.distance() > 500:
        pass
    stop()
    turn(-30)
    straight(6.7)
    turn(-60)


def start():
    s2()
    straight(-30)
    turn(-6.7)
    straight(-10000)
    while not touch.pressed(): pass
    stop()
    straight(60)
    turn(20)
    straight(-65)
    turn(58)

#start()
#s2()
straight(-10000)
while color.color() != Color.BLACK: pass
stop()
ev3.speaker.beep()
wait(500)
while True:
    wait(100)
    if gyros.angle() != 0: gyros.reset_angle(0); print("Reset")
    else: break
ev3.speaker.beep()
wait(500)
sideline()