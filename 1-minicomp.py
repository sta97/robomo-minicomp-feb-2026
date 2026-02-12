from pololu_3pi_2040_robot import robot
import time
line_sensors = robot.LineSensors()
button_a = robot.ButtonA()
display = robot.Display()
motors = robot.Motors()
encoders = robot.Encoders()
speed = 700
# display.fill(0)
# display.text("Press A after cal", 0, 0)
# display.show()
# while not button_a.check():
# 	line_sensors.calibrate()
# while True:
#     display.fill(0)
#     line = line_sensors.read_calibrated()
#     display.text(str(line[2]), 0, 0)
#     display.show()
#     if line[2] > 200:
#         if line[1] > 500 and line[3] < 500:
#             motors.set_speeds(500, 1000)
#         elif line[1] < 500 and line[3] > 500:
#             motors.set_speeds(1000, 500)
#         else:
#             motors.set_speeds(1000, 1000)
#     else:
#           motors.set_speeds(0, 0)

def set_display_text(text):
    display.fill(0)
    display.text(text, 0, 0)
    display.show()
    
def calibrate_line_sensors():
    set_display_text("calibrating")
    time.sleep_ms(3000)
    encoders.get_counts(reset=True)
    c = encoders.get_counts()
    # 360 turn
    while(c[1] < 1000):
        line_sensors.calibrate()
        motors.set_speeds(-speed, speed)
        c = encoders.get_counts()
    motors.set_speeds(0, 0)

def turn_left():
    set_display_text("turning left")
    encoders.get_counts(reset=True)
    c = encoders.get_counts()
    while(c[1] < 235):
        motors.set_speeds(-speed, speed)
        c = encoders.get_counts()
    motors.set_speeds(0, 0)

def turn_right():
    set_display_text("turning right")
    encoders.get_counts(reset=True)
    c = encoders.get_counts()
    while(c[0] < 220):
        motors.set_speeds(speed, -speed)
        c = encoders.get_counts()
    motors.set_speeds(0, 0)
    
def turn_180():
    set_display_text("turning 180")
    encoders.get_counts(reset=True)
    c = encoders.get_counts()
    while(c[1] < 500):
        motors.set_speeds(-speed, speed)
        c = encoders.get_counts()
    motors.set_speeds(0, 0)

def drive_to_intersection():
    set_display_text("to intersection")
    line = line_sensors.read_calibrated()
    while line[0] < 200 and line[4] < 200:
        line = line_sensors.read_calibrated()
        if line[1] > line[3]:
            motors.set_speeds(speed/2, speed)
        elif line[1] < line[3]:
            motors.set_speeds(speed, speed/2)
        else:
            motors.set_speeds(speed, speed)
    motors.set_speeds(0, 0)
    encoders.get_counts(reset=True)
    c = encoders.get_counts()
    while(c[1] < 100):
        motors.set_speeds(500, 500)
        c = encoders.get_counts()
    motors.set_speeds(0, 0)

def drive_to_end_of_line():
    set_display_text("to end of line")
    line = line_sensors.read_calibrated()
    while line[2] > 200:
        line = line_sensors.read_calibrated()
        if line[1] > line[3]:
            motors.set_speeds(speed/2, speed)
        elif line[1] < line[3]:
            motors.set_speeds(speed, speed/2)
        else:
            motors.set_speeds(speed, speed)
    motors.set_speeds(0, 0)

def drive_backwards_cup_size():
    encoders.get_counts(reset=True)
    c = encoders.get_counts()
    while(c[0] > -300):
        motors.set_speeds(-speed, -speed)
        c = encoders.get_counts()
    motors.set_speeds(0, 0)

def main():
    calibrate_line_sensors()
    # get left cup
    drive_to_intersection()
    turn_left()
    drive_to_end_of_line()
    turn_180()
    drive_to_intersection()
    turn_right()
    drive_to_intersection()
    drive_backwards_cup_size()
    turn_180()
    # get right cup
    drive_to_intersection()
    turn_right()
    drive_to_end_of_line()
    turn_180()
    drive_to_intersection()
    turn_left()
    drive_to_intersection()
    set_display_text("end program")
    
    
main()