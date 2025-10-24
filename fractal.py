from tkinter import *
import tkinter as tk
import tkinter.font as tkFont
import os
from tkinter import colorchooser
from tkinter import ttk
import turtle
import random
import math

win = Tk()
win.title("프렉탈 트리 만들기")
win.geometry("960x1080+0+0")

titlefontsty = tkFont.Font(family="맑은 고딕", size=40, weight="bold")
btnfont2 = tkFont.Font(family="맑은 고딕", size = 13)
titlefont = ttk.Label(win, text = "프렉탈 트리 만들기", font = titlefontsty)
titlefont.grid(row=0, column=0, columnspan=3)

def tree_general(branchcolorok, bgcolorok, stemok, treeangleok, flourishnessok, buttonnumber):
    global branchq, bgq, stemq, treeangleq, flourishnessq, buttonnumberq
    branchq = branchcolorok
    bgq = bgcolorok
    stemq = stemok
    treeangleq = treeangleok
    flourishnessq = flourishnessok
    buttonnumberq = buttonnumber

    if bgq == 1:
        global bg, fg
        fg = "#000000"
        bg = "#FFFFFF"
    if stemq == 1:
        global stemwidth
        stemwidth = 1
    if treeangleq == 1:
        global treeangle
        treeangle = 25
    if flourishnessq == 1:
        global flourishness
        flourishness = 100

    onezeropick = Toplevel(win)
    onezeropick.grab_set()
    onezeropick.focus_force()
    onezeropick.geometry("600x300+"+str(round(win.winfo_screenwidth()/2-300))+"+"+str(round(win.winfo_screenheight()/2-150)))
    onezeropick.title("프렉탈 나무 커스텀")

    def askclr(whichone): 
        global colorfg
        colorfg = colorchooser.askcolor()[1]

        if whichone == 1:
            global fg
            colorpreview.config(bg = str(colorfg), fg = str(colorfg))
            fg = str(colorfg)
        else:
            global bg
            colorbgpreview.config(bg = str(colorfg), fg = str(colorfg))
            bg = str(colorfg)

    titlelabel = Label(onezeropick, text = "나무 커스텀 항목", font = btnfont)
    titlelabel.grid(row=0, column=0, sticky='w')
    #foreground color
    if branchcolorok == 1:
        coloraskbtn = Button(onezeropick, text = "가지 색깔 바꾸기", font = btnfont2, command = lambda: askclr(1))
        coloraskbtn.grid(row=1, column=0)
    
        global colorpreview
        colorpreview = Label(onezeropick, text = "   미리 보기   ", fg = "black", bg = "black", font = btnfont2)
        colorpreview.grid(row=1, column=1)
    #background color
    if bgcolorok == 1:
        coloraskbtn2 = Button(onezeropick, text = "배경 색깔 바꾸기", font = btnfont2, command = lambda: askclr(2))
        coloraskbtn2.grid(row=2, column=0)

        global colorbgpreview
        colorbgpreview = Label(onezeropick, text = "   미리 보기   ", fg = "white", bg = "white", font = btnfont2)
        colorbgpreview.grid(row=2, column=1)
    #stemthickness
    if stemok == 1:
        stemwidthlabel = Label(onezeropick, text = "나무 줄기 굵기 설정", font = btnfont)
        stemwidthlabel.grid(row=3, column=0, sticky='w')

        stemsamples = [i+1 for i in range(0, 10)]
        stemcombobox = ttk.Combobox(onezeropick, width = 10, values = stemsamples)
        stemcombobox.set(1)
        stemcombobox.grid(row=3, column=1)
    #treebranchangle
    if treeangleok == 1:
        anglelabel = Label(onezeropick, text = "각도 설정", font = btnfont)
        anglelabel.grid(row=4, column=0, sticky='w')

        angleresult = Label(onezeropick, text = "0°", font = btnfont2)
        angleresult.grid(row=4, column=2, sticky='w')
        
        anglevar = IntVar()
        
        angleselector = ttk.Scale(onezeropick, orient='horizontal', to=90, variable=anglevar, command = lambda e: angleresult.config(text = str(round(angleselector.get()))+"°"))
        angleselector.set(25)
        angleselector.grid(row=4, column=1)
    
    if flourishnessok == 1:
        flourishnesslabel = Label(onezeropick, text = "나뭇가지의 풍성도", font = btnfont)
        flourishnesslabel.grid(row=5, column=0, sticky='w')

        flourishnessresault = Label(onezeropick, text = "100%", font = btnfont2)
        flourishnessresault.grid(row=5, column=2, sticky='w')

        flourishnessvar = IntVar()

        flourishnessselector = ttk.Scale(onezeropick, orient='horizontal', to = 100, variable = flourishnessvar, command = lambda e: flourishnessresault.config(text = str(round(flourishnessselector.get()))+"%"))
        flourishnessselector.set(100)
        flourishnessselector.grid(row=5, column=1)

    #BUTTONACTION!!
    def action_button_draw():
        global fg, bg
        if stemq == 1:
            global stemwidth
            stemwidth = stemcombobox.get()
        if treeangleq == 1:
            global treeangle
            treeangle = round(angleselector.get())
        if flourishnessq == 1:
            global flourishness
            flourishness = round(flourishnessselector.get())

        if buttonnumber == 1:
            
            def draw_branch(branch_length, brush, angle):
                if branch_length > 1:
                    t.pensize(branch_length/10) 
                    brush.forward(branch_length)
                    brush.right(angle)
                    draw_branch(branch_length*0.7, brush, angle)
                    t.pensize(branch_length/10) 
                    brush.left(2*angle)
                    draw_branch(branch_length*0.7, brush, angle)
                    t.pensize(branch_length/10) 
                    brush.right(angle)
                    brush.backward(branch_length)
            screen = turtle.Screen()
            screen.setup(width=1600, height=700)
            screen.bgcolor(bg)
            screen.title("프렉탈 나무")
            screen = turtle.Screen()
            screen.tracer(0, 0)
            root = screen._root
            root.resizable(False, False)

            t = turtle.Turtle()
            t.color(fg)
            t.speed(0)
            t.left(90)
            t.penup()
            t.goto(0, -300)
            t.pendown()
            draw_branch(200, t, treeangle)
            screen.update()
            screen.exitonclick()
        elif buttonnumber == 2:
            def draw_branch(branch_length, brush, angle):
                if branch_length > 5:
                    brush.forward(branch_length)
                    brush.right(angle)
                    draw_branch(branch_length*0.8, brush, angle)
                    brush.left(2*angle)
                    draw_branch(branch_length*0.8, brush, angle)
                    brush.right(angle)
                    brush.backward(branch_length)
            screen = turtle.Screen()
            screen.setup(width=800, height=600)
            screen.tracer(0, 0)
            screen.bgcolor(bg)
            screen.title("수나무")
            root = screen._root
            root.resizable(False, False)
            t = turtle.Turtle()
            t.color(fg)
            t.speed(0)
            t.left(90)
            t.penup()
            t.goto(0, -250)
            t.pendown()
            draw_branch(flourishness, t, treeangle)
            screen.update()
            screen.exitonclick()
        elif buttonnumber == 3:
            def fib_tree(t, n, branch_length):
                if n <= 0:
                    return
                t.forward(branch_length)
                t.left(treeangle)
                fib_tree(t, n - 1, branch_length * (flourishness*0.01))
                t.right(treeangle*2)
                fib_tree(t, n - 2, branch_length * (flourishness*0.01))
                t.left(treeangle)
                t.backward(branch_length)
            def tree_ver_fibonacci():
                screen = turtle.Screen()
                screen.setup(800, 600)
                screen.bgcolor(bg)
                screen.title("작은 나무")
                screen.tracer(0, 0)
                t = turtle.Turtle()
                t.color(fg)
                t.left(90)
                t.speed(0)
                t.penup()
                t.goto(0, -250)
                t.pendown()
                fib_tree(t, 7, flourishness)
                screen.update()
                screen.exitonclick()
            tree_ver_fibonacci()
        elif buttonnumber == 4:
            screen = turtle.Screen()
            t = turtle.Turtle()
            t.hideturtle()
            t.speed(0)
            turtle.bgcolor(str(bg))
            colors = [str(fg)]
            def draw_branch(x, y, length, angle, depth, thickness):
                if depth == 0:
                    return
                t.width(thickness)
                t.color(colors[depth % len(colors)])
                t.up()
                t.goto(x, y)
                t.down()
                t.setheading(angle)
                x2 = x + length * math.cos(math.radians(angle))
                y2 = y + length * math.sin(math.radians(angle))
                t.goto(x2, y2)
                new_length = length * random.uniform(0.7, 0.8)
                new_thickness = max(1, thickness - 1)
                angle_variation = random.randint(15, 35)
                draw_branch(x2, y2, new_length, angle + angle_variation, depth - 1, new_thickness)
                draw_branch(x2, y2, new_length, angle - angle_variation, depth - 1, new_thickness)
            draw_branch(0, -250, 120, treeangle+80, 90, int(stemwidth)+3)
            screen.update()
            t.Terminator()
            turtle.done()
    #BUTTONBUILD
    buildbutton = Button(onezeropick, text = "프렉탈 그리기!", font = btnfont, width = 20, command = action_button_draw)
    buildbutton.grid(row=6, column=0, columnspan=3)

#font declare maintext
btnfont = tkFont.Font(family="맑은 고딕", size=17)


onezero = Button(win, text = "프렉탈 나무", command = lambda: tree_general(1, 1, 0, 1, 0, 1))
onezero.config(width=20, font = btnfont)
onezero.grid(row=1, column=0)

oneone = Button(win, text = "수나무", command = lambda: tree_general(1, 1, 0, 1, 1, 2))
oneone.config(width=20, font = btnfont)
oneone.grid(row=1, column=1)

onetwo = Button(win, text = "작은나무", command = lambda: tree_general(1, 1, 0, 1, 1, 3))
onetwo.config(width=20, font = btnfont)
onetwo.grid(row=1, column=2)

twozero = Button(win, text = "반짝거리는 나무", command = lambda: tree_general(1, 1, 1, 1, 1, 4))
twozero.config(width=20, font = btnfont)
twozero.grid(row=2, column=0)

twoone = Button(win, text = "바오밥나무", command = lambda: tree_general(1, 1, 1, 1, 1, 1))
twoone.config(width=20, font = btnfont)
twoone.grid(row=2, column=1)

twotwo = Button(win, text = "가을 나무", command = lambda: tree_general(1, 1, 1, 1, 1, 1))
twotwo.config(width=20, font = btnfont)
twotwo.grid(row=2, column=2)

threezero = Button(win, text = "벚꽃 나무", command = lambda: tree_general(1, 1, 1, 1, 1, 1))
threezero.config(width=20, font = btnfont)
threezero.grid(row=3, column=0)

win.mainloop()