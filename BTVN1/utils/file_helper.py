import os

def create_log_dir(dir_name):
    if not os.path.exists(dir_name):
        os.mkdir(dir_name)
        return "[INFO] Đã tạo thư mục log."
    return "[INFO] Thư mục log đã tồn tại."