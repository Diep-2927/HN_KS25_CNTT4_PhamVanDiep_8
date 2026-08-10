raw_dishes = [ 
{"name": "Phở Bò Special", "price": 120000, "status": "available"}, 
{"name": " bún chả ", "price": 45000, "status": "available"}, 
{"name": "Lẩu Thái Hải Sản", "price": 250000, "status": "out_of_stock"}, 
{"name": "Gỏi Cuốn Tôm Thịt", "price": 60000, "status": "discontinued"}, 
{"name": "Cơm Tấm Sườn Nướng", "price": 150000, "status": "available"} 
]

def clean_and_validate_dishes(dishes):
    clean_name = dishes.strip().title()
    if clean_name:
        len(clean_name) > 2 and clean_name.isalpha()
    else:
        dishes.remove(dishes)
    return clean_name

clean_and_validate_dishes(raw_dishes)

# def search_dishes(dishes, max_price, status=None):
    