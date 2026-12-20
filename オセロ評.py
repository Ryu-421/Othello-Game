import tkinter
import copy

app=tkinter.Tk()
canvas = tkinter.Canvas(app,width=710,height=640,bg='lightblue',cursor='hand1')
canvas.pack()

text_p=tkinter.StringVar()
text_p.set('PVP')
text_a=tkinter.StringVar()
text_a.set('アシスト OFF')
m=(4,6,8,10,12,14.16,18,20)
player={'1P':'white','2P':'black'}
turn='1P'
yellow=list()
on=set()
first_id=0
mode='pvp'
assist='off'
ban=640
Choice=0
little={}
in_board_info={}
    
def osero():
    global yellow,first_id,st,ban,Choice,masu
    board_info={}
    coordinate={}


    masu=slider.get()
    if(masu==8):
        ban=640
    elif(masu==10):
        ban=640
    elif(masu==16):
        ban=640
    elif(masu==20):
        ban=640
    elif(masu==6):
        ban=636
    elif(masu==12):
        ban=636
    elif(masu==14):
        ban=630
    elif(masu==18):
        ban=630
    

    hyouka={first_id+1:60,first_id+masu:60,first_id+masu**2-(masu-1):60,first_id+masu**2:60,first_id+2:-10,first_id+3:0,first_id+masu-1:-10,first_id+masu-2:0,first_id+masu+1:-10,first_id+masu+2:-90,first_id+2*masu-1:-90,first_id+2*masu:-10,first_id+2*masu+1:0,first_id+2*masu+3:0,first_id+3*masu-2:0,first_id+3*masu:0,first_id+masu**2-3*masu+1:0,first_id+masu**2-3*masu+3:0,first_id+masu**2-2*masu-2:0,first_id+masu**2-2*masu:0,first_id+masu**2-2*masu+1:-10,first_id+masu**2-2*masu+2:-90,first_id+masu**2-masu-1:-90,first_id+masu**2-masu:-10,first_id+masu**2-masu+2:-10,first_id+masu**2-masu+3:0,first_id+masu**2-2:0,first_id+masu**2-1:-10}
    for i in range(first_id+4,first_id+masu-2):
        hyouka[i]=-2
    for i in range(first_id+masu*(masu-1)+4,first_id+masu**2-2):
        hyouka[i]=-2
    for i in range(first_id+masu*3+1,first_id+masu*(masu-4)+2,masu):
        hyouka[i]=-2
    for i in range(first_id+masu*4,first_id+masu*(masu-3)+1,masu):
        hyouka[i]=-2
    for i in range(first_id+masu+3,first_id+masu*2-1):
        hyouka[i]=-3
    for i in range(first_id+masu*(masu-2)+3,first_id+masu*(masu-1)-1):
        hyouka[i]=-3
    for i in range(first_id+masu*2+2,first_id+masu*(masu-3)+3,masu):
        hyouka[i]=-3
    for i in range(first_id+masu*3-1,first_id+masu*(masu-2),masu):
        hyouka[i]=-3
    for i in range(first_id+masu*2+4,first_id+masu*3-2):
        hyouka[i]=-1
    for i in range(first_id+masu*(masu-3)+4,first_id+masu*(masu-2)-2):
        hyouka[i]=-1
    for i in range(first_id+masu*3+3,first_id+masu*(masu-4)+4,masu):
        hyouka[i]=-1
    for i in range(first_id+masu*4-2,first_id+masu*(masu-3)-1,masu):
        hyouka[i]=-1
    for a in range(3,masu-2):
        for i in range(first_id+masu*a+4,first_id+masu*(a+1)-2):
            hyouka[i]=-1
    
    st=0
    for y in range(masu):
        for x in range(masu):
            canvas.create_rectangle(x*(ban/masu),y*(ban/masu),x*(ban/masu)+(ban/masu),y*(ban/masu)+(ban/masu),fill='green',tag='green')
            board_info[int(1000*(x*(ban/masu)+(ban/masu)/2)+y*(ban/masu)+(ban/masu)/2)]='nothing'
            coordinate[(first_id+1,)]=int(1000*(x*(ban/masu)+(ban/masu)/2)+y*(ban/masu)+(ban/masu)/2)
            first_id=first_id+1
    first_id=1
    a=2
    # for y in range(masu):
    #     for x in range(masu):
    #         canvas.create_text(x*(ban/masu)+15,y*(ban/masu)+10,text=hyouka[a])
    #         canvas.create_text(x*(ban/masu)+30,y*(ban/masu)+10,text=a)
    #         a=a+1

    canvas.create_text(675,35,text='ターン',font=18)
    canvas.create_oval(655,50,695,90,fill='white',outline='white')
    canvas.create_rectangle(640,640-540/masu**2*2,675,640,fill='black',outline='black',tag='black')
    canvas.create_rectangle(675,640-540/masu**2*2,710,640,fill='white',outline='white',tag='white')

    canvas.create_oval((masu/2-1)*ban/masu+ban/masu/6,(masu/2-1)*ban/masu+ban/masu/6,(masu/2-1)*ban/masu+ban/masu/6*5,(masu/2-1)*ban/masu+ban/masu/6*5,fill='white',outline='white')
    board_info[int(((masu/2-1)*ban/masu+ban/masu/2)*1000+((masu/2-1)*ban/masu+ban/masu/2))]='white'
    canvas.create_oval(masu/2*ban/masu+ban/masu/6,masu/2*ban/masu+ban/masu/6,masu/2*ban/masu+ban/masu/6*5,masu/2*ban/masu+ban/masu/6*5,fill='white',outline='white')
    board_info[int((masu/2*ban/masu+ban/masu/2)*1000+(masu/2*ban/masu+ban/masu/2))]='white'
    canvas.create_oval(masu/2*ban/masu+ban/masu/6,(masu/2-1)*ban/masu+ban/masu/6,masu/2*ban/masu+ban/masu/6*5,(masu/2-1)*ban/masu+ban/masu/6*5,fill='black')
    board_info[int((masu/2*ban/masu+ban/masu/2)*1000+(masu/2-1)*ban/masu+ban/masu/2)]='black'
    canvas.create_oval((masu/2-1)*ban/masu+ban/masu/6,masu/2*ban/masu+ban/masu/6,(masu/2-1)*ban/masu+ban/masu/6*5,masu/2*ban/masu+ban/masu/6*5,fill='black')
    board_info[int(((masu/2-1)*ban/masu+ban/masu/2)*1000+masu/2*ban/masu+ban/masu/2)]='black'
    

    def coordinate_x(tag):
        return int(tag/1000)

    def coordinate_y(tag):
        return tag-int(tag/1000)*1000

    def Delete():
        canvas.delete('pass')
        canvas.after_cancel(id)



    def check(tag,info):
        global on,in_board_info
        on=set()
        if(player[turn]=='white'):
            enemy='black'
        else:
            enemy='white'
        possible=0
        inpossible=0
        for y in range(int(-1*ban/masu),int(ban/masu+1),int(ban/masu)):
            for x in range(int(-1*ban/masu),int(ban/masu+1),int(ban/masu)):
                stop=0
                a=1
                X=int(x/ban*masu)+2
                Y=int(y/ban*masu)+2
                while(stop!=1):
                    if(tag+(x*a*1000+y*a) in info):
                        if(info[tag+(x*a*1000+y*a)]!=enemy):
                            if(info[tag+(x*a*1000+y*a)]==player[turn]):
                                if(a!=1):
                                    stop=1
                                    possible=1
                                    on.add(X*10+Y)
                                elif(a==1):
                                    stop=1
                                    inpossible=inpossible+1
                            elif(info[tag+(x*a*1000+y*a)]=='nothing'):
                                stop=1
                                inpossible=inpossible+1
                    else:
                        stop=1
                        inpossible=inpossible+1
                    a=a+1
        if(possible==1):
            return 'true'
        elif (inpossible==9):
            return 'false'

        
    def put_on(tag):
        global on
        for y in range(-1,2):
            for x in range(-1,2):
                if((x+2)*10+(y+2) in on):
                        a=1
                        while(board_info[int(tag+x*ban/masu*a*1000+y*ban/masu*a)]!=player[turn]):
                            canvas.create_oval(coordinate_x(tag)-ban/masu/3+x*ban/masu*a,coordinate_y(tag)-ban/masu/3+y*ban/masu*a,coordinate_x(tag)+ban/masu/3+x*ban/masu*a,coordinate_y(tag)+ban/masu/3+y*ban/masu*a,fill=player[turn],outline=player[turn])
                            board_info[int(tag+x*ban/masu*a*1000+y*ban/masu*a)]=player[turn]
                            a=a+1
        on=set()

    def Yellow():
        global on,turn,id,yellow
        yellow=list()
        a=0
        for i in range(first_id+1,masu**2+first_id+1):
            if(board_info[coordinate[i,]]=='nothing'):
                if(check(coordinate[i,],board_info)=='true'):
                    a=1
                    yellow.append(i)
                    if(assist=='on'):
                        canvas.itemconfig((i,),fill='yellow')            
        if(a==0):
            canvas.create_text(320,320,text='パス',font=('HG丸ｺﾞｼｯｸM-PRO',100),fill='lightblue',tag='pass')
            id=canvas.after(2000,Delete)
            canvas.after(2000,Delete)
            if(turn=='1P'):
                turn='2P'
                canvas.create_oval(655,50,695,90,fill='black',outline='black')
            elif(turn=='2P'):
                turn='1P'
                canvas.create_oval(655,50,695,90,fill='white',outline='white')
        on=set()
    
    def Finish():
        global finish
        white=0 
        black=0
        nothing=0
        for y in range(masu):
            for x in range(masu):
                if(board_info[int(1000*(x*ban/masu+ban/masu/2)+y*ban/masu+ban/masu/2)]=='white'):
                    white=white+1
                elif(board_info[int(1000*(x*ban/masu+ban/masu/2)+y*ban/masu+ban/masu/2)]=='black'):
                    black=black+1
                elif(board_info[int(1000*(x*ban/masu+ban/masu/2)+y*ban/masu+ban/masu/2)]=='nothing'):
                    nothing=nothing+1
                canvas.coords('white',675,640-540/masu**2*white,710,640)
                canvas.coords('black',640,640-540/masu**2*black,675,640)
        if(nothing==0):
            if(white==black):
                canvas.create_text(320,320,text='ドロー',font=('HG丸ｺﾞｼｯｸM-PRO',100),fill='yellow')
                finish='true'
            elif(white>=black):
                canvas.create_text(320,320,text='White WIN',font=('HG丸ｺﾞｼｯｸM-PRO',100),fill='yellow')
                finish='true'
            elif(white<=black):
                canvas.create_text(320,320,text='Black WIN',font=('HG丸ｺﾞｼｯｸM-PRO',100),fill='yellow')
                finish='true'
        if(white==0):
            canvas.create_text(320,320,text='Black WIN',font=('HG丸ｺﾞｼｯｸM-PRO',100),fill='yellow')
            finish='true'
        if(black==0):
            canvas.create_text(320,320,text='White WIN',font=('HG丸ｺﾞｼｯｸM-PRO',100),fill='yellow')                   
            finish='true'


    def AI():
        global Choice,in_board_info,on,turn
        point=list()
        for h in yellow:
            in_board_info=copy.deepcopy(board_info)
            white=0
            black=0
            check(coordinate[h,],in_board_info)
            for y in range(-1,2):
                for x in range(-1,2):
                    if((x+2)*10+(y+2) in on):
                            a=1
                            while(in_board_info[int(coordinate[h,]+x*ban/masu*a*1000+y*ban/masu*a)]!=player[turn]):
                                in_board_info[int(coordinate[h,]+x*ban/masu*a*1000+y*ban/masu*a)]=player[turn]
                                a=a+1
                            in_board_info[coordinate[h,]]=player[turn]
            for i in range(first_id+1,masu**2+first_id+1):
                if(in_board_info[coordinate[i,]]=='white'):
                    white=white+hyouka[i]
                elif(in_board_info[coordinate[i,]]=='black'):
                    black=black+hyouka[i]
            a=0
            turn='1P'
            for k in range(first_id+1,masu**2+first_id+1):
                if(in_board_info[coordinate[k,]]=='nothing'):
                    if(check(coordinate[k,],in_board_info)=='true'):
                        a=a-1
            turn='2P'
            if(a==0):
                a=1000
            point.append(black-white+a)       
        turn='2P'
        Choice=yellow[point.index(max(point))]


    def click(event):
        global turn,finish,ai,st
        if(st==0):    
            if(canvas.find_closest(event.x,event.y) in coordinate):
                tag=coordinate[canvas.find_closest(event.x,event.y)]
                if(mode=='com'):
                    if(turn=='2P'):
                        return
                if(board_info[tag]=='nothing'):
                    if(check(tag,board_info)=='true'):
                        canvas.delete('red')
                        canvas.itemconfig('green',fill='green')
                        canvas.create_oval(coordinate_x(tag)-ban/masu/3,coordinate_y(tag)-ban/masu/3,coordinate_x(tag)+ban/masu/3,coordinate_y(tag)+ban/masu/3,fill=player[turn],outline=player[turn],)
                        put_on(tag)
                        board_info[tag]=player[turn]
                        if(turn=='1P'):
                            turn='2P'
                            canvas.create_oval(655,50,695,90,fill='black',outline='black')
                        else:
                            turn='1P'
                            canvas.create_oval(655,50,695,90,fill='white',outline='white')
                        Finish()
                        if(finish=='false'):
                            Yellow()
                            if(mode=='com'):
                                canvas.itemconfig('green',fill='green')
                                ai=canvas.after(1500,Com)
                                canvas.after(1500,Com)
                                canvas.after_cancel(ai)
                            if(yellow==[]):
                                Yellow()
                            
                    else:
                        canvas.create_oval(event.x-640/masu/10,event.y-640/masu/10,event.x+640/masu/10,event.y+640/masu/10,fill='red',outline='red',tag='red')
                else:
                    canvas.create_oval(event.x-640/masu/10,event.y-640/masu/10,event.x+640/masu/10,event.y+640/masu/10,fill='red',outline='red',tag='red')
            else:
                canvas.create_oval(event.x-640/masu/10,event.y-640/masu/10,event.x+640/masu/10,event.y+640/masu/10,fill='red',outline='red',tag='red')
        

    def Com():
        global turn,finish,ai,yellow,st
        st=1
        AI()
        tag=coordinate[Choice,]
        canvas.delete('red')
        canvas.itemconfig('green',fill='green')
        canvas.create_oval(coordinate_x(tag)-640/masu/3,coordinate_y(tag)-640/masu/3,coordinate_x(tag)+640/masu/3,coordinate_y(tag)+640/masu/3,fill=player[turn],outline=player[turn],)
        check(tag,board_info)
        put_on(tag)
        board_info[tag]=player[turn]
        if(turn=='1P'):
            turn='2P'
            canvas.create_oval(655,50,695,90,fill='black',outline='black')
        else:
            turn='1P'
            canvas.create_oval(655,50,695,90,fill='white',outline='white')
        Finish()
        if(finish=='false'):
            Yellow()
            st=0
            if(yellow==[]):
                Yellow()
                canvas.itemconfig('green',fill='green')
                ai=canvas.after(1500,Com)
                canvas.after(1500,Com)
                canvas.after_cancel(ai)
                    
    Yellow()
    canvas.bind(sequence='<ButtonPress-1>',func=click)

def start():
        global finish,first_id
        finish='false'
        first_id=first_id+1
        button1.place_forget()
        button2.place_forget()
        button3.place_forget()
        slider.place_forget()
        label.place_forget()
        osero()

def MODE():
    global mode
    if(mode=='pvp'):
        mode='com'
        text_p.set('COM')
    elif(mode=='com'):
        mode='pvp'
        text_p.set('PVP')

def ASSIST():
    global assist
    if(assist=='off'):
        assist='on'
        text_a.set('アシスト ON')
    elif(assist=='on'):
        assist='off'
        text_a.set('アシスト OFF')


canvas.create_text(355,100,text='オセロ',font=('HG丸ｺﾞｼｯｸM-PRO',100),fill='black')
button1=tkinter.Button(app,text='start',font=('HG丸ｺﾞｼｯｸM-PRO',30),width=10,heigh=1,command=start)
button1.place(x=250,y=220)
button2=tkinter.Button(app,textvariable=text_p,font=('HG丸ｺﾞｼｯｸM-PRO',30),width=10,heigh=1,command=MODE)
button2.place(x=250,y=300)
button3=tkinter.Button(app,textvariable=text_a,font=('HG丸ｺﾞｼｯｸM-PRO',30),width=10,heigh=1,command=ASSIST)
button3.place(x=250,y=380)
label=tkinter.Label(app,text='マス目',font=('HG丸ｺﾞｼｯｸM-PRO',20),width=10,heigh=1)
label.place(x=250,y=465)
slider=tkinter.Scale(app,from_=4,to=20,orient=tkinter.HORIZONTAL,resolution=2,width=40,length=215,sliderlength=20)
slider.set(8)
slider.place(x=250,y=497)


app.mainloop()