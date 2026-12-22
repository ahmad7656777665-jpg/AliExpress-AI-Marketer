import os
from datetime import datetime

def create_post(name, price, link):
    return f"""
🔥 اكتشف هذا المنتج المميز!

✨ {name}

💰 السعر: {price}

🛍️ شاهد المنتج من هنا:
{link}

لا تفوت الفرصة! ❤️

#AliExpress #عروض #تسوق_ذكي
"""

def main():
    name = os.getenv("PRODUCT_NAME", "منتج مميز من AliExpress")
    price = os.getenv("PRODUCT_PRICE", "غير محدد")
    link = os.getenv("PRODUCT_LINK", "")

    if not link:
        raise ValueError("يجب إضافة رابط المنتج")

    post = create_post(name, price, link)

    with open("post.txt", "w", encoding="utf-8") as file:
        file.write(post)

    print("تم إنشاء المنشور بنجاح!")
    print(post)

if __name__ == "__main__":
    main()
