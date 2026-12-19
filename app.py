import json
import os
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
TEN_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tu_vung.json")

def doc_du_lieu():
    # Kiểm tra nếu file chưa tồn tại hoặc rỗng
    if not os.path.exists(TEN_FILE) or os.path.getsize(TEN_FILE) == 0:
        du_lieu_mau = [
            {"anh": "Algorithm", "viet": "Thuật toán"},
            {"anh": "Variable", "viet": "Biến số"},
            {"anh": "Database", "viet": "Cơ sở dữ liệu"}
        ]
        luu_du_lieu(du_lieu_mau)
        return du_lieu_mau
        
    with open(TEN_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except Exception:
            return []

def luu_du_lieu(danh_sach):
    with open(TEN_FILE, "w", encoding="utf-8") as f:
        json.dump(danh_sach, f, ensure_ascii=False, indent=2)

@app.route("/")
def trang_chu():
    danh_sach = doc_du_lieu()
    tong = len(danh_sach)
    vi_tri = request.args.get("vi_tri", 0, type=int)
    lat = request.args.get("lat", 0, type=int)  # 1 = xem nghĩa tiếng Việt
    
    tu = None
    if tong > 0:
        vi_tri = vi_tri % tong
        tu = danh_sach[vi_tri]
        
    return render_template("index.html", tu=tu, vi_tri=vi_tri, tong=tong, lat=lat)

@app.route("/them", methods=["POST"])
def them_tu():
    anh = request.form.get("anh")
    viet = request.form.get("viet")
    if anh and viet:
        danh_sach = doc_du_lieu()
        danh_sach.append({"anh": anh.strip(), "viet": viet.strip()})
        luu_du_lieu(danh_sach)
        return redirect(url_for("trang_chu", vi_tri=len(danh_sach) - 1))
    return redirect(url_for("trang_chu"))

@app.route("/xoa/<int:vi_tri>", methods=["GET", "POST"])
def xoa_tu(vi_tri):
    danh_sach = doc_du_lieu()
    if 0 <= vi_tri < len(danh_sach):
        danh_sach.pop(vi_tri)
        luu_du_lieu(danh_sach)
    next_pos = vi_tri if vi_tri < len(danh_sach) else max(0, len(danh_sach) - 1)
    return redirect(url_for("trang_chu", vi_tri=next_pos))

if __name__ == "__main__":
    app.run(debug=True, port=5000)