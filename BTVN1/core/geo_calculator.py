from math import sqrt

def calculate_distance(lat1, lon1, lat2, lon2):
    # Sử dụng công thức khoảng cách Euclide như logic cũ của bạn
    x = lat2 - lat1
    y = lon2 - lon1
    return sqrt(x**2 + y**2) * 111