import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from pathlib import Path
from library import Library
from config import NAME, TAG, FIELDS, STARTER

def main():
    db=Library(Path.home()/('.'+NAME.lower())/'library.json',STARTER)
    w=tk.Tk(); w.title(NAME); w.geometry('850x620'); w.configure(bg='#123d32')
    tk.Label(w,text=NAME, font=('Arial',28,'bold'),bg='#123d32',fg='#f4d58d').pack(pady=12)
    tk.Label(w,text=TAG,bg='#123d32',fg='white').pack()
    body=tk.Frame(w,bg='#fff8e7'); body.pack(fill='both',expand=True,padx=16,pady=16)
    search=tk.StringVar(); ttk.Entry(body,textvariable=search).pack(fill='x',padx=8,pady=8)
    listing=tk.Listbox(body,height=7); listing.pack(fill='x',padx=8)
    entries=[]; indices=[]; selected=[None]
    for field in FIELDS:
        tk.Label(body,text=field,bg='#fff8e7').pack(anchor='w',padx=8)
        e=tk.Text(body,height=3,wrap='word'); e.pack(fill='both',expand=True,padx=8); entries.append(e)
    def refresh(*_):
        listing.delete(0,'end'); indices.clear()
        for i,r in enumerate(db.rows):
            if search.get().lower() in ' '.join(r).lower(): indices.append(i); listing.insert('end',r[0])
    def load(_):
        if not listing.curselection(): return
        selected[0]=indices[listing.curselection()[0]]
        for e,v in zip(entries,db.rows[selected[0]]): e.delete('1.0','end'); e.insert('1.0',v)
    def new():
        selected[0]=None
        for e in entries: e.delete('1.0','end')
    def save():
        try: db.put([e.get('1.0','end-1c') for e in entries],selected[0]); refresh(); new()
        except (ValueError,OSError) as exc: messagebox.showerror(NAME,str(exc))
    def export():
        p=filedialog.asksaveasfilename(defaultextension='.txt')
        if p: db.export(p)
    def quiz():
        import random
        r=random.choice(db.rows); answer=simpledialog.askstring(NAME,r[0])
        if answer is not None: messagebox.showinfo(NAME,('Correct! ' if answer.strip().casefold()==r[1].strip().casefold() else 'Review: ')+r[1])
    buttons=tk.Frame(body,bg='#fff8e7'); buttons.pack(pady=8)
    for label,fn in [('New',new),('Save',save),('Export text',export)]: ttk.Button(buttons,text=label,command=fn).pack(side='left',padx=5)
    if NAME=='StudyPocket':
        from tkinter import simpledialog
        ttk.Button(buttons,text='Quiz',command=quiz).pack(side='left')
    listing.bind('<<ListboxSelect>>',load); search.trace_add('write',refresh); refresh(); w.mainloop()
if __name__=='__main__': main()
