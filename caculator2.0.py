#caculator
import tkinter as tk

root = tk.Tk()
root.title("calculator")
root.geometry("400x400")
root.configure(bg="#2b2b2b")
root.resizable(False,False)

mylabel = tk.Label(root, fg="red", text="CalQ", font=("Comic Sans MS", 18), bg="#2b2b2b")
mylabel.pack(pady=20)

entry = tk.Entry(root, font=("Comic Sans MS", 16), width=20, highlightthickness=3, highlightbackground="#a0a0a0", highlightcolor="#6e6e6e", bg="#d2e4e6", state="readonly")
entry.pack(pady=20)

def display(num):
    entry.config(state="normal")
    entry.insert(tk.END, str(num))
    entry.config(state="readonly")
    entry.xview(tk.END)

def clear():
    entry.config(state="normal")
    entry.delete(0, tk.END)
    entry.config(state="readonly")

def back():
    current_text = entry.get()
    if current_text:
        entry.config(state="normal")
        entry.delete(len(current_text) - 1, tk.END)
        entry.config(state="readonly")


def cal(equation, i):
    sub = 0
    
    def parse_num(val):
        try:
            return int(val)
        except ValueError:
            return float(val)

    # Check operators locally within the current context
    has_mul_div = any(op in equation for op in ["/", "x"])
    has_div_local = "/" in equation

    if equation[i] == "/":
        sub = parse_num(equation[i-1]) / parse_num(equation[i+1])
        if isinstance(sub, float) and sub.is_integer():
            sub = int(sub)
        del equation[(i-1):(i+2)]
        equation.insert((i-1), str(sub))
        return True

    elif equation[i] == "x" and not has_div_local:
        sub = parse_num(equation[i-1]) * parse_num(equation[i+1])
        if isinstance(sub, float) and sub.is_integer():
            sub = int(sub)
        del equation[(i-1):(i+2)]
        equation.insert((i-1), str(sub))
        return True

    elif equation[i] == "+" and not has_mul_div:
        sub = parse_num(equation[i-1]) + parse_num(equation[i+1])
        if isinstance(sub, float) and sub.is_integer():
            sub = int(sub)
        del equation[(i-1):(i+2)]
        equation.insert((i-1), str(sub))
        return True
 
    elif equation[i] == "-" and not has_mul_div:
        sub = parse_num(equation[i-1]) - parse_num(equation[i+1])
        if isinstance(sub, float) and sub.is_integer():
            sub = int(sub)
        del equation[(i-1):(i+2)]
        equation.insert((i-1), str(sub))
        return True
    else:
        return False


def final():
    s = entry.get()
    equation = []
    num = ""
    for ch in s:
        if ch in "x-+/()":
            if num != "":
                equation.append(num)
                num = ""
            equation.append(ch)
        else:
            num = num + ch
            
    if num != "":
        equation.append(num)

    while "(" in equation:
        start = -1
        end = -1
        for idx, val in enumerate(equation):
            if val == "(":
                start = idx
            elif val == ")" and start != -1:
                end = idx
                break
        
        if start != -1 and end != -1:
            sub_eq = equation[start+1:end]
            
            i = 0
            while i < len(sub_eq):
                if sub_eq[i] in ("/", "x"):
                    if cal(sub_eq, i):
                        i = 0  
                        continue
                i += 1
                
            i = 0
            while i < len(sub_eq):
                if sub_eq[i] in ("+", "-"):
                    if cal(sub_eq, i):
                        i = 0
                        continue
                i += 1
                
            equation[start:end+1] = sub_eq
        else:
            break

    i = 0
    while i < len(equation):
        if equation[i] in ("/", "x"):
            if cal(equation, i):
                i = 0
                continue
        i += 1

    i = 0
    while i < len(equation):
        if equation[i] in ("+", "-"):
            if cal(equation, i):
                i = 0
                continue
        i += 1

    entry.config(state="normal")
    entry.delete(0, "end")
    if equation:
        entry.insert(0, equation[0])
    entry.config(state="readonly")


btn_frame = tk.Frame(root, bg="#d2e4e6")
btn_frame.pack()

btn1 = tk.Button(btn_frame, text="1", font=("Comic Sans MS", 12), fg="white", bg="#4a4a4a", width="5", padx=5, pady=5, command=lambda: display(1))
btn1.grid(row=0, column=0)
btn2 = tk.Button(btn_frame, text="2", font=("Comic Sans MS", 12), fg="white", bg="#4a4a4a", width="5", padx=5, pady=5, command=lambda: display(2))
btn2.grid(row=0, column=1)
btn3 = tk.Button(btn_frame, text="3", font=("Comic Sans MS", 12), fg="white", bg="#4a4a4a", width="5", padx=5, pady=5, command=lambda: display(3))
btn3.grid(row=0, column=2)
btn4 = tk.Button(btn_frame, text="4", font=("Comic Sans MS", 12), fg="white", bg="#4a4a4a", width="5", padx=5, pady=5, command=lambda: display(4))
btn4.grid(row=1, column=0)
btn5 = tk.Button(btn_frame, text="5", font=("Comic Sans MS", 12), fg="white", bg="#4a4a4a", width="5", padx=5, pady=5, command=lambda: display(5))
btn5.grid(row=1, column=1)
btn6 = tk.Button(btn_frame, text="6", font=("Comic Sans MS", 12), fg="white", bg="#4a4a4a", width="5", padx=5, pady=5, command=lambda: display(6))
btn6.grid(row=1, column=2)
btn7 = tk.Button(btn_frame, text="7", font=("Comic Sans MS", 12), fg="white", bg="#4a4a4a", width="5", padx=5, pady=5, command=lambda: display(7))
btn7.grid(row=2, column=0)
btn8 = tk.Button(btn_frame, text="8", font=("Comic Sans MS", 12), fg="white", bg="#4a4a4a", width="5", padx=5, pady=5, command=lambda: display(8))
btn8.grid(row=2, column=1)
btn9 = tk.Button(btn_frame, text="9", font=("Comic Sans MS", 12), fg="white", bg="#4a4a4a", width="5", padx=5, pady=5, command=lambda: display(9))
btn9.grid(row=2, column=2)
btn10 = tk.Button(btn_frame, text="0", font=("Comic Sans MS", 12), fg="white", bg="#4a4a4a", width="5", padx=5, pady=5, command=lambda: display(0))
btn10.grid(row=3, column=0)
btn_c = tk.Button(btn_frame, text="C", font=("Comic Sans MS", 12), fg="white", bg="#4a4a4a", width="5", padx=5, pady=5, command=lambda: clear())
btn_c.grid(row=3, column=1)
btn_e = tk.Button(btn_frame, text="=", font=("Comic Sans MS", 12), fg="white", bg="#4a4a4a", width="5", padx=5, pady=5, command=lambda: final())
btn_e.grid(row=3, column=2)

btn_plus = tk.Button(btn_frame, text="+", font=("Comic Sans MS", 12), fg="white", bg="#6e6e6e", width="5", padx=5, pady=5, command=lambda: display("+"))
btn_plus.grid(row=0, column=3)
btn_min = tk.Button(btn_frame, text="-", font=("Comic Sans MS", 12), fg="white", bg="#6e6e6e", width="5", padx=5, pady=5, command=lambda: display("-"))
btn_min.grid(row=1, column=3)
btn_multi = tk.Button(btn_frame, text="x", font=("Comic Sans MS", 12), fg="white", bg="#6e6e6e", width="5", padx=5, pady=5, command=lambda: display("x"))
btn_multi.grid(row=2, column=3)
btn_div = tk.Button(btn_frame, text="/", font=("Comic Sans MS", 12), fg="white", bg="#6e6e6e", width="5", padx=5, pady=5, command=lambda: display("/"))
btn_div.grid(row=3, column=3)
btn_brac1 = tk.Button(btn_frame, text="(", font=("Comic Sans MS", 12), fg="white", bg="#6e6e6e", width="5", padx=5, pady=5, command=lambda: display("("))
btn_brac1.grid(row=4, column=0)
btn_brac2 = tk.Button(btn_frame, text=")", font=("Comic Sans MS", 12), fg="white", bg="#6e6e6e", width="5", padx=5, pady=5, command=lambda: display(")"))
btn_brac2.grid(row=4, column=1)
btn_back = tk.Button(btn_frame, text="←", font=("Comic Sans MS", 12), fg="white", bg="#6e6e6e", width="5", padx=5, pady=5, command=lambda: back())
btn_back.grid(row=4, column=2, columnspan=2,sticky="we")

root.mainloop()