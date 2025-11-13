import MySQLdb as mdb
conn = mdb.connect('localhost','root','','demo_27_05')
def get_products():
    cur = conn.cursor()
    cur.execute(f"select product.id,product_type.name,product.name,article,material.name,COALESCE(sum(product_shop.time),0) from product inner join product_type on product_type.id = product.type_id inner join material on material.id = product.material_id left join product_shop on product_shop.product_id = product.id group by product.id")
    res = cur.fetchall()
    cur.close()
    return res

def get_materials():
    cur = conn.cursor()
    cur.execute(f"select name from material")
    res = cur.fetchall()
    cur.close()
    return res

def get_types():
    cur = conn.cursor()
    cur.execute(f"select name from product_type")
    res = cur.fetchall()
    cur.close()
    return res

def get_type_id(name):
    cur = conn.cursor()
    cur.execute(f"select id from product_type where name = '{name}'")
    res = cur.fetchall()
    cur.close()
    return res[0][0]

def get_material_id(name):
    cur = conn.cursor()
    cur.execute(f"select id from material where name = '{name}'")
    res = cur.fetchall()
    cur.close()
    return res[0][0]


def insert_product(type,article,price,material,number,name):
    cur = conn.cursor()
    cur.execute(f"INSERT INTO `product`( `type_id`, `article`, `min_price`, `material_id`, `material_number`, `name`) VALUES({type},'{article}',{price},{material},{number},'{name}')")
    conn.commit()
    cur.close()

def get_data(id):
    cur = conn.cursor()
    cur.execute(f"select product_type.name,product.name,article,material.name,min_price,material_number from product inner join product_type on product_type.id = product.type_id inner join material on material.id = product.material_id where product.id = {id}")
    res = cur.fetchall()
    cur.close()
    return res[0]

def update_product(id,type,article,price,material,number,name):
    cur = conn.cursor()
    cur.execute(f"UPDATE `product` SET `type_id`={type},`article`='{article}',`min_price`={price},`material_id`={material},`material_number`={number},`name`='{name}' WHERE id = {id}")
    conn.commit()
    cur.close()

def delete(id):
    cur = conn.cursor()
    cur.execute(f"delete from product where id = {id}")
    conn.commit()
    cur.close()

def get_shops(id):
    cur = conn.cursor()
    cur.execute(f"select shop.name ,people,time from product_shop inner join shop on shop.id = product_shop.shop_id where product_id = {id}")
    res = cur.fetchall()
    cur.close()
    return res