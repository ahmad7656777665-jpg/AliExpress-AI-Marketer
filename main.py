import json
from datetime import datetime

def create_post(product):
    name = product["name"]
    price = product["price"]
    link = product["link"]
    image = product["image"]

    post = f"""
🔥 عرض مميز من AliExpress!

✨ {name}

💰 السعر: {price}

🛒 اكتشف المنتج واطلبه من هنا:
{link}

📸 صورة المنتج:
{image}

لا تفوت العرض! ❤️

#AliExpress #تسوق_ذكي #عروض
"""
    return post.strip()


def main():
    print("================================")
    print("   AliExpress AI Marketing Agent")
    print("================================")

    product = {
        "name": input("اسم المنتج: "),
        "price": input("السعر: "),
        "link": input("رابط التسويق بالعمولة: "),
        "image": input("رابط صورة المنتج: ")
    }

    post = create_post(product)

    with open("post.txt", "w", encoding="utf-8") as file:
        file.write(post)

    print("\nتم تجهيز المنشور بنجاح!")
    print(post)


if __name__ == "__main__":
    main()
