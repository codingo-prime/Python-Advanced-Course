# JSON / CSV / XML



# import json

# students = [
#     {
#         "id": 1,
#         "name": "ali alizade",
#         "age": 25,
#         "grades": [18, 19.5, 20]
#     },
#     {
#         "id": 2,
#         "name": "morad javadi",
#         "age": 23,
#         "grades": [17, 18.5, 19]
#     }
# ]

# with open("students.json", "w") as f:
#     json.dump(students, f, ensure_ascii=False, indent=4)
    
# print("students saved in JSON file.")


# with open("students.json", "r") as f:
#     data = json.load(f)
    
# for s in data:
#     avg = sum(s['grades']) / len(s['grades'])
#     print(f"{s['name']} => GPA: {avg:.2f}")




import csv

# products = [
#     {
#         "name": "لپ تاپ",
#         "price": 45000000,
#         "stock": 5
#     },
#     {
#         "name": "موس",
#         "price": 850000,
#         "stock": 50
#     },
#     {
#         "name": "کیبورد",
#         "price": 1200000,
#         "stock": 30
#     }
# ]

# with open("products.csv", "w", encoding="utf-8-sig", newline="") as f:
#     headers = ["name", "price", "stock"]
#     writer = csv.DictWriter(f, fieldnames=headers)
#     writer.writeheader()
#     writer.writerows(products)
    
# print("products saved in CSV file.")


# with open("products.csv", "r", encoding="utf-8-sig") as f:
#     reader = csv.DictReader(f)
#     print("موجودی کم:")
#     for row in reader:
#         if int(row["stock"]) < 10:
#             print(f"⚠ {row['name']} فقط {row['stock']} تا مونده!")
            
            


# import xml.etree.ElementTree as ET

# root = ET.Element("bookstore")

# book1 = ET.SubElement(root, "book")
# book1.set("id", "101")
# ET.SubElement(book1, 'title').text = 'آموزش پایتون پیشرفته'
# ET.SubElement(book1, 'author').text = 'علی رضایی'
# ET.SubElement(book1, 'price').text = '98000'

# book2 = ET.SubElement(root, "book", id="102")
# ET.SubElement(book1, 'title').text = 'جنگو از صفر تا صد'
# ET.SubElement(book1, 'author').text = 'سارا محمدی'

# tree = ET.ElementTree(root)
# tree.write("bookstore.xml", encoding='utf-8', xml_declaration=True)
# print("bookstore saved in XML file.")


# tree = ET.parse("bookstore.xml")
# root = tree.getroot()

# print("کتاب های موجود:")
# for book in root.findall('book'):
#     title = book.find('title').text
#     author = book.find('author').text
#     price = book.find('price').text if book.find('price') is not None else 'نامخشص'
#     print(f"• {title} | {author} | قیمت: {price} تومان")