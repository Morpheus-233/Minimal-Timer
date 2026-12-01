from PySide6.QtWidgets import QLabel,QPushButton,QVBoxLayout,QHBoxLayout,QSpinBox,QMainWindow,QApplication,QWidget,QAbstractSpinBox
from PySide6.QtCore import QTimer,Qt,Slot,QTime,QDateTime
import sys
import time
import pygame

current_time=0
pygame.mixer.init()
flag=0
running=0

#Main Window Currently For Displaying The Time
class MainWindow(QMainWindow):
    def __init__(self):
        global current_time
        super().__init__()
        container=QWidget()
        #SpinBox
        self.spinbox1=QSpinBox()
        self.spinbox2=QSpinBox()
        self.spinbox3=QSpinBox()
        
        self.spinbox1.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)
        self.spinbox2.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)
        self.spinbox3.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)

        self.setCentralWidget(container)
        #Timer window updating the Label Every Second 
        timer=QTimer(self)
        timer.timeout.connect(self.subtract_second)
        timer.start(1000) # 1000 Milliseconds = 1 Second

        #Set Time Button
        self.set_time_button=QPushButton("Set Time")
        self.set_time_button.clicked.connect(self.set_time)

        #Layouts  Horizontol and Vertical
        layout=QHBoxLayout(container)
        layout2=QVBoxLayout()
        
        #Resume Button
        resume_button=QPushButton("Click me to Resume")
        resume_button.clicked.connect(self.resume_action)

        #Label Which Should Display The Current Time 
        self.label=QLabel()
        self.convert_time()
        
        #Add 1 Minute Button
        self.minute_button=QPushButton("Add 1 Minute")
        self.minute_button.clicked.connect(self.add_minute)

        #Reading Values From The Spinboxes
        self.spinbox1.valueChanged.connect(self.read_values)
        self.spinbox2.valueChanged.connect(self.read_values)
        self.spinbox3.valueChanged.connect(self.read_values)

        #Add Widgets
        layout.addWidget(resume_button)
        layout2.addWidget(self.label)
        layout.addWidget(self.spinbox1)
        layout.addWidget(self.spinbox2)
        layout.addWidget(self.spinbox3)
        layout2.addWidget(self.minute_button)
        layout.addLayout(layout2)
        layout2.addWidget(self.set_time_button)

    def convert_time(self):
        #Converting Time into Hours Minutes and Seconds
        global current_time
        hours=current_time//3600
        minutes=(current_time%3600)//60
        seconds=current_time%60
        text=f"Hours:{hours}:Minutes:{minutes}:Seconds{seconds}"
        self.label.setText(text)

    def add_minute(self):
        global current_time
        current_time+=60
        self.convert_time()
        print(current_time)

    def subtract_second(self):
        global running
        if running==True:
            global current_time
            if current_time>0:
                current_time-=1
                if current_time==0:
                    pygame.mixer.music.load("alarm.wav")
                    pygame.mixer.music.play()
                else:
                    pygame.mixer.music.stop()

        self.convert_time()
        return current_time
       
    def resume_action(self):
        global running
        pygame.mixer.music.stop()
        running=1-running
        if current_time>0:
            self.spinbox1.setVisible(False)
            self.spinbox2.setVisible(False)
            self.spinbox3.setVisible(False)
        self.make_set_time_visible()
            
                
    def read_values(self):
        global current_time
        hours=self.spinbox1.value()
        minutes=self.spinbox2.value()
        seconds=self.spinbox3.value()
        current_time=(hours*3600)+(minutes*60)+(seconds)
        self.convert_time()

    def set_time(self):
        global current_time
        global flag
        #Vanishing The Spinboxes
        flag=1-flag
        if current_time==0 and pygame.mixer.music.get_busy()==False:
            self.spinbox1.setVisible(True)
            self.spinbox2.setVisible(True)
            self.spinbox3.setVisible(True)

    def make_set_time_visible(self):
        global current_time
        if current_time>0 or pygame.mixer.music.get_busy()==True:
            self.set_time_button.setVisible(False)
        else:
            self.set_time_button.setVisible(True)


if __name__=="__main__":
    app=QApplication(sys.argv)
    window=MainWindow()
    window.resize(400,200)
    window.show()
    app.exec()
    sys.exit()









        





