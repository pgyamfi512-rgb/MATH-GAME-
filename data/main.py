import tkinter
import customtkinter
import sqlite3
import bcrypt
import os
import re
import subprocess
import sys
from tkinter import *
from tkinter import messagebox

from PIL import Image, ImageTk

#dir_path = os.path.dirname(os.path.realpath(__file__))

SCREEN_WIDTH = 680
SCREEN_HEIGHT = 480

app = customtkinter.CTk()
app.title( "Login" )
app.geometry(f"{SCREEN_WIDTH}x{SCREEN_HEIGHT}")
app.resizable(width=False, height=False)
app.config(bg = "#000000")
font1 = ("Arial", 45)
font2 = ("Helvetica", 17)
font3 = ("Helvetica", 13)
font4 = ("Helvetica", 25, "bold", "underline")

conn = sqlite3.connect("data.db")
cursor = conn.cursor()

abs_game_path = os.path.abspath("game.py")
abs_python_path = os.path.abspath(sys.executable)

cursor.execute('''
   CREATE TABLE IF NOT EXISTS users(
                username TEXT NOT NULL,
                password TEXT NOT NULL)''')

def check_email(email):
    regex = r'^\w+([\.-]?\w+)*@\w+([\.-]?\w+)*(\.\w{2,3})+$'
    if re.search(regex, email):
        return True
    else:
        return False

def signup():
    username = username_entry.get()
    password = password_entry.get()
    if username != '' and password != '' and check_email(username):
        cursor.execute('Select Username From users WHERE username=?', [username])
        if cursor.fetchone() is not None:
            messagebox.showerror('Error', 'Username already exists.')
        else:
            encoded_password = password.encode('utf-8')
            hashed_password = bcrypt.hashpw(encoded_password, bcrypt.gensalt())
            #print(hashed_password)
            cursor.execute('INSERT INTO users Values(?, ?)', [username,hashed_password])
            conn.commit()
            messagebox.showinfo('Success', 'Account has been created, please Login.')
    else:
        messagebox.showerror('Error', 'Invalid email or empty password.')

def login() :
    frame1.destroy()
    frame2 = customtkinter.CTkFrame(app,bg_color='#000000', fg_color= '#000000', width=SCREEN_WIDTH, height=SCREEN_HEIGHT)
    frame2.place(x=0,y=0)

    image1 = PhotoImage(file="loginbg.png")
    image1_label = Label(frame2,image=image1, bg='#000000')
    image1_label.place(x=0,y=0)
    frame2.image1 = image1

    login_label2 = customtkinter.CTkLabel(frame2,font=font1, text="Log In",text_color='#fff',bg_color='#000000')
    login_label2.place(x=280,y=80)

    global username_entry2
    global password_entry2

    username_entry2 = customtkinter.CTkEntry(frame2,font=font2,text_color='#fff',fg_color= '#000000',bg_color='#000000',border_color='#ffffff',border_width=3,placeholder_text='Email',placeholder_text_color='#a3a3a3', width=200,height=50)
    username_entry2.place(x=SCREEN_WIDTH/2 - 100,y= 2 * SCREEN_HEIGHT / 6)

    password_entry2 = customtkinter.CTkEntry(frame2,font=font2,show='*' ,text_color='#fff',fg_color= '#000000',bg_color='#000000',border_color='#ffffff',border_width=3,placeholder_text='Password',placeholder_text_color='#a3a3a3', width=200,height=50)
    password_entry2.place(x=SCREEN_WIDTH/2 - 100,y= 3 * SCREEN_HEIGHT / 6)

    login_button2 = customtkinter.CTkButton(frame2,command=login_account,font=font2, text_color='#ffffff', text='Login',fg_color= '#000000',hover_color='#a3a3a3',cursor ='hand2', width=40)
    login_button2.place(x=SCREEN_WIDTH/2 - 20,y=4 * SCREEN_HEIGHT / 6)

def login_account():
    username = username_entry2.get()
    password = password_entry2.get()
    if username != '' and password != '' and check_email(username):
        cursor.execute('Select password From users WHERE username=?', [username])
        result = cursor.fetchone()
        if result:
            if bcrypt.checkpw(password.encode('utf-8'), result [0]):
                messagebox.showinfo('Success', 'Logged in succesfully.')

                try:
                    # Start the game process
                    subprocess.Popen([abs_python_path, abs_game_path, username])
                except OSError as e:
                    messagebox.showerror("Error", f"Failed to launch game: {e}")
                finally:
                    # The login script can exit cleanly
                    exit()

                exit()
            else:
                messagebox.showerror('Error', 'Invalid password.')    
        else:
            messagebox.showerror('Error', 'Invalid username.')
    else:
        messagebox.showerror('Error', 'Missing or Invalid Email')




frame1 = customtkinter.CTkFrame(app,bg_color='#000000',fg_color='#000000',width=SCREEN_WIDTH, height=SCREEN_HEIGHT)
frame1.place(x=0,y=0)

image1 = PhotoImage(file="signupbg.png")
image1_label = Label(frame1,image=image1,bg ='#000000')
image1_label.place(x=0,y=0)

signup_label = customtkinter.CTkLabel(frame1,font =font1,text='Sign Up', text_color="#fff",bg_color='#000000')
signup_label.place(x=SCREEN_WIDTH/2 - 80,y=80)

username_entry = customtkinter.CTkEntry(frame1,font=font2,text_color='#fff',fg_color= '#000000',bg_color='#000000',border_color='#ffffff',border_width=3,placeholder_text='Email',placeholder_text_color='#a3a3a3', width=200,height=50)
username_entry.place(x=SCREEN_WIDTH/2 - 100, y= 2 * SCREEN_HEIGHT / 6)

password_entry = customtkinter.CTkEntry(frame1,font=font2,show='*' ,text_color='#fff',fg_color= '#000000',bg_color='#000000',border_color='#ffffff',border_width=3,placeholder_text='Password',placeholder_text_color='#a3a3a3', width=200,height=50)
password_entry.place(x=SCREEN_WIDTH/2 - 100,y= 3 * SCREEN_HEIGHT / 6)

signup_button = customtkinter.CTkButton(frame1,command = signup,font=font2,text_color='#fff', text= 'Sign up',fg_color='#000000',hover_color='#a3a3a3', bg_color='#000000',cursor = 'hand2',corner_radius=5,width=120, border_color = '#a3a3a3')
signup_button.place(x=SCREEN_WIDTH/2 - 60,y= 4 * SCREEN_HEIGHT / 6)

login_label = customtkinter.CTkLabel(frame1,font=font3, text="  Already have an account?",text_color='#fff',bg_color='#000000')
login_label.place(x=210, y=5 * SCREEN_HEIGHT / 6)

login_button = customtkinter.CTkButton(frame1,command = login ,font=font4, text_color='#85a9ff', text='Login',fg_color= '#000000',hover_color='#212121',cursor ='hand2', width=40)
login_button.place(x=370, y=5 * SCREEN_HEIGHT / 6)

app.mainloop()
