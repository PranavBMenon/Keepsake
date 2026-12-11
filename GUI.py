import customtkinter as ctk
app = ctk.CTk()
app.title("Keepsake")
app.geometry("1200x600")


sidebar = ctk.CTkFrame(app,width=230,corner_radius=20)
sidebar.pack(side="left",fill="y")
sidebar.pack_propagate(False)
title = ctk.CTkLabel(sidebar,text="Keepsake",font=("Arial",24,"bold"))
title.pack(pady=15)
add_folder = ctk.CTkButton(sidebar,text="+ Add Folder")
add_folder.pack(padx=15,pady=10,fill="x")
main_content=ctk.CTkFrame(app,fg_color="#121111")
main_content.pack(side="right",fill="both",expand=True)
entry_frame=ctk.CTkFrame(main_content,fg_color="#121111")
entry_frame.pack(fill="x", padx=20, pady=10)
search_bar=ctk.CTkEntry(entry_frame,placeholder_text="Search for an image...",height=60,corner_radius=50)
search_bar.pack(side="left",padx=10,pady=30,fill="x",expand=True)
search_button=ctk.CTkButton(entry_frame,text="Search",height=60,corner_radius=50,font=("Arial",18))
search_button.pack(side="right")

app.mainloop()