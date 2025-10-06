from flask import Flask, render_template

# Khởi tạo ứng dụng Flask
app = Flask(__name__)

# Định nghĩa hàm xử lý dữ liệu

@app.route("/data")
def display_data():
   
    # 1. Đinh nghĩa đọc từ file nào? 
    file_path = './4RESTfull_API/local_data.txt'
    data_content =""
    
    # 2. Lây dữ liệu từ file thông qua phương thức with open
    try:
        with open(file_path, 'r',encoding='utf-8') as f:
            data_content=f.read()
    except FileNotFoundError:
        data_content ="Lỗi: Không tìm thấy file, vui lòng kiểm tra lại!"
    except Exception as e:
        data_content =f"Lỗi không xác định khi đọc file: {str(e)}"
    # 3. Chuyển nội dung đã đọc (data_content) đến template để hiển thị
    # Tham số 'file_data' sẽ được sử dụng trong HTML
    return render_template('data_display.html', file_data = data_content)
# Route mặc định trang chủ
@app.route("/")
def index():
    return '<h1>Ứng Dụng Đọc File</h1><p>Truy cập đường dẫn: <a href="/data">/data</a> để xem nội dung file.</p>'

# chạy ứng dụng:
if __name__ =="__main__":
    app.run(debug=True)



