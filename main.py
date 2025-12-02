import tkinter as tk
from tkinter import messagebox
import pyodbc
import datetime



# 資料庫連線設定
# SQL沒開密碼
conn = pyodbc.connect(
    'DRIVER={ODBC Driver 17 for SQL Server};'
    'SERVER=localhost;'
    'DATABASE=character_1;'
    'Trusted_Connection=yes;'
)
cursor = conn.cursor()

root = tk.Tk()
root.title("BanG Dream! 角色資料管理系統")
root.geometry("900x680")

def clear_entries(entry_dict):
    for entry in entry_dict.values():
        entry.delete(0, tk.END)

# 系統選單
menu_frame = tk.Frame(root)
menu_frame.pack(pady=20)

tk.Label(menu_frame, text="系統選單", font=("Arial", 14)).grid(row=0, column=0, columnspan=3, pady=10)

# 清螢幕
def show_frame(frame):
    for f in (menu_frame, query_frame, insert_frame, insert_va_frame, delete_frame, position_query_frame, band_query_frame, query_age_frame ,relation_frame,insert_relation,specific_band_frame,modify_character_frame):
        f.pack_forget()
    frame.pack(pady=10)

    
    if frame == menu_frame:
        age_input_entry.delete(0, tk.END)


# 基礎
tk.Button(menu_frame, text="查詢角色", width=20, command=lambda: show_frame(query_frame)).grid(row=1, column=0, pady=5)
tk.Button(menu_frame, text="新增角色", width=20, command=lambda: show_frame(insert_frame)).grid(row=2, column=0, pady=5)
tk.Button(menu_frame, text="新增聲優", width=20, command=lambda: show_frame(insert_va_frame)).grid(row=3, column=0, pady=5)
tk.Button(menu_frame, text="刪除角色", width=20, command=lambda: show_frame(delete_frame)).grid(row=4, column=0, pady=5)
tk.Button(menu_frame, text="列出所有角色", width=20, command=lambda: show_all_characters()).grid(row=5, column=0, pady=5)
tk.Button(menu_frame, text="新增親屬關係", width=20, command=lambda: show_frame(insert_relation)).grid(row=6, column=0, pady=5)
tk.Button(menu_frame, text="列出所有聲優", width=20, command=lambda: show_all_voice_actors()).grid(row=7, column=0, pady=5)
tk.Button(menu_frame, text="列出所有樂團", width=20, command=lambda: show_all_band()).grid(row=8, column=0, pady=5)
def show_modify_character():
    show_frame(modify_character_frame)

tk.Button(menu_frame, text="修改角色資訊", width=20, command=show_modify_character).grid(row=9, column=0, pady=5)

# 進階
def goto_position_query():
    show_frame(position_query_frame)
tk.Button(menu_frame, text="查詢特定位置的角色", width=20, command=goto_position_query).grid(row=1, column=1, padx=10, pady=5)

def goto_band_query():
    show_frame(band_query_frame)
tk.Button(menu_frame, text="查詢特定樂團的角色", width=20, command=goto_band_query).grid(row=2, column=1, padx=10, pady=5)

def perform_age_query():
    show_frame(query_age_frame)
tk.Button(menu_frame, text="查詢超過特定年齡的聲優", width=20, command=perform_age_query).grid(row=3, column=1, padx=10, pady=5)

def show_relationship():
    show_frame(relation_frame)
tk.Button(menu_frame, text="列出特定角色的所有親屬", width=20, command=show_relationship).grid(row=4, column=1, padx=10, pady=5)

def show_specific_band():
    show_frame(specific_band_frame)
tk.Button(menu_frame, text="查詢成團超過n年\n且至少有m位成員的樂團", width=20,  command=show_specific_band).grid(row=5, column=1, padx=10, pady=5)


modify_character_frame = tk.Frame(root)

tk.Label(modify_character_frame, text="輸入角色編號").pack()
modify_id_entry = tk.Entry(modify_character_frame)
modify_id_entry.pack()

def load_character_data():
    try:
        char_id = int(modify_id_entry.get())
        cursor.execute("SELECT * FROM character WHERE character_id = ?", (char_id,))
        result = cursor.fetchone()

        if result:
            first_name_var.set(result.first_name)
            last_name_var.set(result.last_name)
            birthdate_var.set(result.birthdate)
            height_var.set(result.height)
            voice_actor_var.set(result.voice_actor_id)
            band_id_var.set(result.band_id)
            position_var.set(result.band_position)
        else:
            messagebox.showerror("錯誤", "查無此角色")
    except Exception as e:
        messagebox.showerror("錯誤", str(e))

tk.Button(modify_character_frame, text="載入角色資料", command=load_character_data).pack(pady=5)

# 修改欄位
first_name_var = tk.StringVar()
last_name_var = tk.StringVar()
birthdate_var = tk.StringVar()
height_var = tk.StringVar()
voice_actor_var = tk.StringVar()
band_id_var = tk.StringVar()
position_var = tk.StringVar()

tk.Label(modify_character_frame, text="名字").pack()
tk.Entry(modify_character_frame, textvariable=first_name_var).pack()
tk.Label(modify_character_frame, text="姓氏").pack()
tk.Entry(modify_character_frame, textvariable=last_name_var).pack()
tk.Label(modify_character_frame, text="生日(YYYY-MM-DD)").pack()
tk.Entry(modify_character_frame, textvariable=birthdate_var).pack()
tk.Label(modify_character_frame, text="身高").pack()
tk.Entry(modify_character_frame, textvariable=height_var).pack()
tk.Label(modify_character_frame, text="聲優編號").pack()
tk.Entry(modify_character_frame, textvariable=voice_actor_var).pack()
tk.Label(modify_character_frame, text="樂團編號").pack()
tk.Entry(modify_character_frame, textvariable=band_id_var).pack()
tk.Label(modify_character_frame, text="團內職位").pack()
tk.Entry(modify_character_frame, textvariable=position_var).pack()

def update_character():
    try:
        char_id = int(modify_id_entry.get())
        cursor.execute("""
            UPDATE character SET
                first_name = ?,
                last_name = ?,
                birthdate = ?,
                height = ?,
                voice_actor_id = ?,
                band_id = ?,
                band_position = ?
            WHERE character_id = ?
        """, (
            first_name_var.get(),
            last_name_var.get(),
            birthdate_var.get(),
            height_var.get(),
            voice_actor_var.get(),
            band_id_var.get(),
            position_var.get(),
            char_id
        ))
        conn.commit()
        messagebox.showinfo("成功", "角色資訊已更新")
    except Exception as e:
        messagebox.showerror("錯誤", str(e))

tk.Button(modify_character_frame, text="更新角色資料", command=update_character).pack(pady=10)
tk.Button(modify_character_frame, text="回主選單", command=lambda: show_frame(menu_frame)).pack(pady=5)

# --- specific_band_frame ---
specific_band_frame = tk.Frame(root)
tk.Label(specific_band_frame, text="查詢成團超過特定時間且至少有n位成員的樂團", font=("Arial", 12)).pack(pady=10)

input_frame = tk.Frame(specific_band_frame)
input_frame.pack(pady=5)

tk.Label(input_frame, text="至少成立幾年:").grid(row=0, column=0)
k_input = tk.Entry(input_frame)
k_input.grid(row=0, column=1)

tk.Label(input_frame, text="至少幾位團員:").grid(row=1, column=0)
n_input = tk.Entry(input_frame)
n_input.grid(row=1, column=1)

result_text = tk.Text(specific_band_frame, height=15, width=80)
result_text.pack(pady=10)

# 查成立超過特定年數且至少有n個成員的樂團
def search_specific_band():
    result_text.delete("1.0", tk.END)
    try:
        k = int(k_input.get())
        n = int(n_input.get())
        current_year = datetime.datetime.now().year
        
        query = '''
        SELECT b.band_id, b.band_name, COUNT(c.character_id) AS member_count, (? - b.since_year) AS years
        FROM band b
        JOIN character c ON b.band_id = c.band_id
        GROUP BY b.band_id, b.band_name, b.since_year
        HAVING COUNT(c.character_id) >= ? AND (? - b.since_year) >= ?
        '''

        cursor.execute(query, (current_year, n, current_year, k))
        rows = cursor.fetchall()

        if not rows:
            result_text.insert(tk.END, "查無符合條件的樂團\n")
        else:
            for row in rows:
                result_text.insert(tk.END, f"樂團編號: {row.band_id}, 樂團名稱: {row.band_name}, 團員數: {row.member_count}, 已成立: {row.years} 年\n")
    except ValueError:
        messagebox.showerror("輸入錯誤", "請輸入正確的整數格式")

tk.Button(specific_band_frame, text="查詢", command=search_specific_band).pack(pady=5)
tk.Button(specific_band_frame, text="回主選單", command=lambda: show_frame(menu_frame)).pack(pady=5)


# 親屬frame
insert_relation = tk.Frame(root)

tk.Label(insert_relation, text="新增角色親屬關係", font=("Arial", 14)).pack(pady=10)

# 輸入欄位
tk.Label(insert_relation, text="角色1的編號:").pack()
id1_entry = tk.Entry(insert_relation)
id1_entry.pack()

tk.Label(insert_relation, text="角色2的編號:").pack()
id2_entry = tk.Entry(insert_relation)
id2_entry.pack()

tk.Label(insert_relation, text="兩角色間的關係:").pack()
relation_entry = tk.Entry(insert_relation)
relation_entry.pack()

insert_relation_result = tk.Label(insert_relation, text="", fg="red")
insert_relation_result.pack(pady=10)

def insert_relation_to_db():
    id1 = id1_entry.get().strip()
    id2 = id2_entry.get().strip()
    relation = relation_entry.get().strip()

    # 清空提示
    insert_relation_result.config(text="", fg="red")

    if not id1 or not id2 or not relation:
        insert_relation_result.config(text="請完整填寫所有欄位")
        return

    if id1 == id2:
        insert_relation_result.config(text="兩個角色不能相同")
        return

    try:
        # 檢查角色是否存在
        cursor.execute("SELECT COUNT(*) FROM character WHERE character_id = ?", (id1,))
        if cursor.fetchone()[0] == 0:
            insert_relation_result.config(text=f"角色 ID {id1} 不存在。")
            return

        cursor.execute("SELECT COUNT(*) FROM character WHERE character_id = ?", (id2,))
        if cursor.fetchone()[0] == 0:
            insert_relation_result.config(text=f"角色 ID {id2} 不存在。")
            return

        # 插入親屬關係
        cursor.execute(
            "INSERT INTO relation (id_1, id_2, relationship) VALUES (?, ?, ?)",
            (id1, id2, relation)
        )
        conn.commit()
        insert_relation_result.config(text="新增成功！", fg="green")
        id1_entry.delete(0, tk.END)
        id2_entry.delete(0, tk.END)
        relation_entry.delete(0, tk.END)

    except Exception as e:
        insert_relation_result.config(text=f"錯誤：{e}", fg="red")

# 按鈕
tk.Button(insert_relation, text="確定新增", command=insert_relation_to_db).pack(pady=5)
tk.Button(insert_relation, text="返回主選單", command=lambda: show_frame(menu_frame)).pack(pady=5)


# --- 親屬查詢介面 ---
relation_frame = tk.Frame(root)

# 輸入欄與標籤
tk.Label(relation_frame, text="請輸入欲查詢的角色編號:", font=("Arial", 12)).pack(pady=5)
relation_char_id_entry = tk.Entry(relation_frame)
relation_char_id_entry.pack(pady=5)

# 顯示結果區域
relation_result_text = tk.Text(relation_frame, height=15, width=60)
relation_result_text.pack(pady=10)

def query_relationship():
    char_id = relation_char_id_entry.get().strip()
    relation_result_text.delete("1.0", tk.END)

    if not char_id:
        relation_result_text.insert(tk.END, "請輸入角色 ID。\n")
        return

    try:
        # 查詢該角色的姓名
        cursor.execute("SELECT first_name, last_name FROM character WHERE character_id = ?", (char_id,))
        character = cursor.fetchone()
        if not character:
            relation_result_text.insert(tk.END, f"找不到 ID 為 {char_id} 的角色。\n")
            return

        full_name = f"{character[0]} {character[1]}"
        relation_result_text.insert(tk.END, f"【{full_name}】的親屬有：\n\n")

        # 查詢與該角色有親屬關係的其他角色（雙向關係）
        cursor.execute("""
            SELECT c.first_name, c.last_name, r.relationship
            FROM relation r
            JOIN character c ON c.character_id = r.id_2
            WHERE r.id_1 = ?
            UNION
            SELECT c.first_name, c.last_name, r.relationship
            FROM relation r
            JOIN character c ON c.character_id = r.id_1
            WHERE r.id_2 = ?
        """, (char_id, char_id))

        relatives = cursor.fetchall()
        if not relatives:
            relation_result_text.insert(tk.END, "沒有找到任何親屬資料。\n")
        else:
            for f_name, l_name, relation in relatives:
                relation_result_text.insert(tk.END, f"- {f_name} {l_name}（關係：{relation}）\n")

    except Exception as e:
        relation_result_text.insert(tk.END, f"查詢發生錯誤：{str(e)}\n")

tk.Button(relation_frame, text="查詢親屬", command=query_relationship).pack(pady=5)
tk.Button(relation_frame, text="回主選單", width=20, command=lambda: show_frame(menu_frame)).pack(pady=10)



# 茶超過特定年齡的聲優
query_age_frame = tk.Frame(root)
tk.Label(query_age_frame, text="請輸入年齡：", font=("Arial", 12)).pack(pady=10)
age_input_entry = tk.Entry(query_age_frame)
age_input_entry.pack(pady=5)

def show_older_voice_actors(age_limit):
    try:
        cursor.execute("SELECT voice_actor_id, first_name, last_name, birth_date, subsidiary FROM voice_actor")
        rows = cursor.fetchall()
        result_window = tk.Toplevel(root)
        result_window.title(f"年齡大於 {age_limit} 歲的聲優")
        text = tk.Text(result_window, width=70, height=30)
        text.pack()

        today = datetime.datetime.today().date()

        for row in rows:
            birth_date = row.birth_date
            if isinstance(birth_date, datetime.datetime):
             birth_date = birth_date.date()
            
            age = (today - birth_date).days // 365

            if age > age_limit:
                text.insert(tk.END, f"""
聲優編號: {row.voice_actor_id}
姓名: {row.first_name} {row.last_name}
生日: {birth_date}
年齡: {age} 歲
所屬事務所: {row.subsidiary}
----------------------------------------
""")
    except Exception as e:
        messagebox.showerror("錯誤", str(e))

def on_age_query():
    try:
        age = int(age_input_entry.get())
        show_older_voice_actors(age)
    except ValueError:
        messagebox.showerror("錯誤", "請輸入有效的年齡數字")

tk.Button(query_age_frame, text="查詢", command=on_age_query).pack(pady=5)
tk.Button(query_age_frame, text="回主選單", width=20, command=lambda: show_frame(menu_frame)).pack(pady=10)




# --- 查詢特定位置角色畫面 ---
position_query_frame = tk.Frame(root)
tk.Label(position_query_frame, text="請選擇樂團位置", font=("Arial", 14)).pack(pady=10)

def query_by_position(position):
    try:
        cursor.execute("""
            SELECT c.first_name, c.last_name, va.first_name, va.last_name
            FROM character c
            LEFT JOIN voice_actor va ON c.voice_actor_id = va.voice_actor_id
            WHERE c.band_position = ?
        """, position)
        rows = cursor.fetchall()
        result_window = tk.Toplevel(root)
        result_window.title(f"{position} 位置角色與聲優")
        text = tk.Text(result_window, width=70, height=20)
        text.pack()

        if rows:
            for row in rows:
                character_name = f"{row[0]} {row[1]}"
                va_name = f"{row[2]} {row[3]}"
                text.insert(tk.END, f"角色: {character_name} | 聲優: {va_name}\n")
        else:
            text.insert(tk.END, "無符合角色\n")
    except Exception as e:
        messagebox.showerror("錯誤", str(e))

positions = ["vocal", "guitar", "bass", "keyboard", "drum"]
for pos in positions:
    btn = tk.Button(position_query_frame, text=pos, width=20,
                    command=lambda p=pos: query_by_position(p))
    btn.pack(pady=3)

tk.Button(position_query_frame, text="回主選單", width=20, command=lambda: show_frame(menu_frame)).pack(pady=10)

# 查某個樂團的所有成員
band_query_frame = tk.Frame(root)
tk.Label(band_query_frame, text="請選擇樂團", font=("Arial", 14)).pack(pady=10)

bands = [
    "myGO!!!!!",
    "AveMujica",
    "Poppinparty",  # 不能有那個逗號，會error
    "Mofonica",
    "Afterglow",
    "Roselia",
    "Pastel*Palettes",
    "RAISE A SUILEN",
    "Hello, Happy World!"
]

def query_by_band(band_name):
    try:
        cursor.execute("""
            SELECT c.first_name, c.last_name, va.first_name, va.last_name, c.band_position
            FROM character c
            LEFT JOIN voice_actor va ON c.voice_actor_id = va.voice_actor_id
            LEFT JOIN band b ON c.band_id = b.band_id
            WHERE b.band_name = ?
        """, band_name)
        rows = cursor.fetchall()
        result_window = tk.Toplevel(root)
        result_window.title(f"{band_name} 樂團角色與聲優")
        text = tk.Text(result_window, width=80, height=25)
        text.pack()

        if rows:
            for row in rows:
                character_name = f"{row[0]} {row[1]}"
                va_name = f"{row[2]} {row[3]}"
                band_pos = row[4]
                text.insert(tk.END, f"角色: {character_name} | 位置: {band_pos} | 聲優: {va_name}\n")
        else:
            text.insert(tk.END, "無符合角色\n")
    except Exception as e:
        messagebox.showerror("錯誤", str(e))

for band in bands:
    btn = tk.Button(band_query_frame, text=band, width=30,
                    command=lambda b=band: query_by_band(b))
    btn.pack(pady=3)

tk.Button(band_query_frame, text="回主選單", width=20, command=lambda: show_frame(menu_frame)).pack(pady=10)



# 查特定cid的角色(列出資訊)
query_frame = tk.Frame(root)
tk.Label(query_frame, text="查詢角色 ID:").pack()
query_id_entry = tk.Entry(query_frame)
query_id_entry.pack()

query_output = tk.Text(query_frame, height=6, width=60)
query_output.pack(pady=5)

def query_character():
    try:
        character_id = int(query_id_entry.get())
        cursor.execute("""
            SELECT 
                c.character_id,
                c.first_name,
                c.last_name,
                c.birthdate,
                c.height,
                va.first_name AS va_first,
                va.last_name AS va_last,
                b.band_name,
                c.band_position
            FROM character c
            LEFT JOIN voice_actor va ON c.voice_actor_id = va.voice_actor_id
            LEFT JOIN Band b ON b.band_id = c.band_id
            WHERE c.character_id = ?
        """, character_id)
        row = cursor.fetchone()
        query_output.delete("1.0", tk.END)

        if row:
            output_text = (
                f"角色編號: {row.character_id}\n"
                f"角色姓名: {row.first_name} {row.last_name}\n"
                f"角色生日: {row.birthdate}\n"
                f"角色身高: {row.height} 公分\n"
                f"角色聲優: {row.va_first} {row.va_last}\n"
                f"角色所屬樂團: {row.band_name}\n"
                f"角色樂團擔任位置: {row.band_position}\n"
            )
            query_output.insert(tk.END, output_text)
        else:
            query_output.insert(tk.END, "查無此角色")
    except Exception as e:
        messagebox.showerror("錯誤", str(e))

tk.Button(query_frame, text="查詢", command=query_character).pack(pady=5)
tk.Button(query_frame, text="回主選單", command=lambda: show_frame(menu_frame)).pack(pady=5)

# 新增角色畫面
insert_frame = tk.Frame(root)
insert_fields = {}

tk.Label(insert_frame, text="新增角色資料：", font=("Arial", 12)).pack()
insert_area = tk.Frame(insert_frame)
insert_area.pack()

fields = ["角色編號", "角色姓氏", "角色名字", "角色生日", "角色身高", "擔當聲優編號", "所屬樂團編號", "負責位置"]
for i, field in enumerate(fields):
    tk.Label(insert_area, text=field, width=15, anchor="e").grid(row=i, column=0)
    entry = tk.Entry(insert_area)
    entry.grid(row=i, column=1, padx=5, pady=2)
    insert_fields[field] = entry

def insert_character():
    try:
        data = [insert_fields[f].get() for f in fields]
        data[0] = int(data[0])  # character_id
        data[5] = int(data[5])  # voice_actor_id
        data[4] = float(data[4])  # height
        cursor.execute("""
            INSERT INTO character (character_id, first_name, last_name, birthdate, height, voice_actor_id, band_id, band_position)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, data)
        conn.commit()
        messagebox.showinfo("成功", "角色新增成功！")
        clear_entries(insert_fields)
    except Exception as e:
        messagebox.showerror("錯誤", str(e))

tk.Button(insert_frame, text="確認新增角色", command=insert_character).pack(pady=10)
tk.Button(insert_frame, text="回主選單", command=lambda: show_frame(menu_frame)).pack()

# 新增聲優畫面
insert_va_frame = tk.Frame(root)
insert_va_fields = {}

tk.Label(insert_va_frame, text="新增聲優", font=("Arial", 12)).pack()
insert_va_area = tk.Frame(insert_va_frame)
insert_va_area.pack()

for field in ["聲優編號", "姓氏", "名字", "生日", "所屬事務所"]:
    tk.Label(insert_va_area, text=field, width=15, anchor="e").grid(row=len(insert_va_fields), column=0)
    entry = tk.Entry(insert_va_area)
    entry.grid(row=len(insert_va_fields), column=1, padx=5, pady=2)
    insert_va_fields[field] = entry

def insert_voice_actor():
    try:
        data = [insert_va_fields[f].get() for f in insert_va_fields]
        data[0] = int(data[0])  # voice_actor_id
        cursor.execute("""
            INSERT INTO voice_actor (voice_actor_id, first_name, last_name, birth_date, subsidiary)
            VALUES (?, ?, ?, ?, ?)
        """, data)
        conn.commit()
        messagebox.showinfo("成功", "聲優新增成功！")
        clear_entries(insert_va_fields)
    except Exception as e:
        messagebox.showerror("錯誤", str(e))

tk.Button(insert_va_frame, text="確認新增", command=insert_voice_actor).pack(pady=10)
tk.Button(insert_va_frame, text="回主選單", command=lambda: show_frame(menu_frame)).pack()

# 刪除角色畫面
delete_frame = tk.Frame(root)
tk.Label(delete_frame, text="輸入欲刪除角色 ID：").pack()
delete_id_entry = tk.Entry(delete_frame)
delete_id_entry.pack()

def delete_character():
    try:
        character_id = int(delete_id_entry.get())
        cursor.execute("DELETE FROM character WHERE character_id = ?", character_id)
        conn.commit()
        messagebox.showinfo("成功", f"角色ID {character_id} 已刪除")
        delete_id_entry.delete(0, tk.END)
    except Exception as e:
        messagebox.showerror("錯誤", str(e))

tk.Button(delete_frame, text="刪除角色", command=delete_character).pack(pady=10)
tk.Button(delete_frame, text="回主選單", command=lambda: show_frame(menu_frame)).pack()

def show_all_band():
    try:
        cursor.execute("""
             SELECT 
                b.band_id,
                b.band_name,
                b.since_year,
                COUNT(c.character_id) AS num
            FROM band b
            LEFT JOIN character c ON b.band_id = c.band_id
            GROUP BY b.band_id, b.band_name, b.since_year
        """)
        rows = cursor.fetchall()
        result_window = tk.Toplevel(root)
        result_window.title("樂團清單")
        text = tk.Text(result_window, width=90, height=30)
        text.pack()

        for row in rows:
            text.insert(tk.END, f"""
樂團編號: {row.band_id}
樂團名稱: {row.band_name}
樂團成員數: {row.num}
成立年分: {row.since_year}
----------------------------------------
""")
    except Exception as e:
        messagebox.showerror("錯誤", str(e))


# 列出所有角色
def show_all_characters():
    try:
        cursor.execute("""
            SELECT 
                c.character_id,
                c.first_name,
                c.last_name,
                c.birthdate,
                c.height,
                va.first_name AS va_first,
                va.last_name AS va_last,
                b.band_name,
                c.band_position
            FROM character c
            LEFT JOIN voice_actor va ON c.voice_actor_id = va.voice_actor_id
            LEFT JOIN Band b ON c.band_id = b.band_id
        """)
        rows = cursor.fetchall()
        result_window = tk.Toplevel(root)
        result_window.title("所有角色清單")
        text = tk.Text(result_window, width=90, height=30)
        text.pack()

        for row in rows:
            text.insert(tk.END, f"""
角色編號: {row.character_id}
角色姓名: {row.first_name} {row.last_name}
角色生日: {row.birthdate}
角色身高: {row.height} 公分
角色聲優: {row.va_first} {row.va_last}
角色所屬樂團: {row.band_name}
角色樂團擔任位置: {row.band_position}
----------------------------------------
""")
    except Exception as e:
        messagebox.showerror("錯誤", str(e))

# 列出所有聲優
def show_all_voice_actors():
    try:
        cursor.execute("SELECT voice_actor_id, first_name, last_name, birth_date, subsidiary FROM voice_actor")
        rows = cursor.fetchall()
        result_window = tk.Toplevel(root)
        result_window.title("所有聲優清單")
        text = tk.Text(result_window, width=70, height=30)
        text.pack()

        for row in rows:
            text.insert(tk.END, f"""
聲優編號: {row.voice_actor_id}
姓名: {row.first_name} {row.last_name}
生日: {row.birth_date}
所屬事務所: {row.subsidiary}
----------------------------------------
""")
    except Exception as e:
        messagebox.showerror("錯誤", str(e))

show_frame(menu_frame)
root.mainloop()
