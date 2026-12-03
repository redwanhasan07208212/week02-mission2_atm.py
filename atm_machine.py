"""
এটি একটি সাধারণ ATM প্রোগ্রাম, যেখানে ব্যবহারকারী তার অ্যাকাউন্ট থেকে টাকা তুলতে পারে।
"""
initial_amount = 25000
user_pin = 1234
attempts = 0
authenticated = False

while attempts < 3:
    pin = int(input("আপনার PIN দিন: "))
    if pin == user_pin:
        print("ATM-এ স্বাগতম!")
        authenticated = True
        while True:
            amount = int(input("কত টাকা তুলবেন? (বাতিল করতে 0 দিন): "))
            if amount == 0:
                print("লেনদেন বাতিল করা হয়েছে।")
                break
            elif amount < 0:
                print("সঠিক পরিমাণ দিন।")
            elif amount > 20000:
                print("একবারে সর্বোচ্চ ৳20,000 তোলা যাবে।")
            elif amount > initial_amount:
                print("আপনার ব্যালান্স যথেষ্ট নয়।")
            elif amount % 500 != 0:
                print("৳500-এর গুণিতক দিন।")
            else:
                num_1000_notes = amount // 1000
                num_500_notes = (amount % 1000) // 500
                initial_amount -= amount
                print(f"লেনদেন সফল হয়েছে! আপনি ৳{amount} তুলেছেন।")
                print(f"নোট: ৳1000 × {num_1000_notes}টা, ৳500 × {num_500_notes}টা।")
                print(f"বাকি ব্যালান্স: ৳{initial_amount}।")

                another_transaction = input("আরেকটা লেনদেন করবেন? (y/n): ")
                if another_transaction.lower() != 'y':
                    print("ATM ব্যবহার করার জন্য ধন্যবাদ। বিদায়!")
                    break
        break
    else:
        attempts += 1
        if attempts < 3:
            print(f"ভুল PIN! {3 - attempts} প্রচেষ্টা বাকি আছে।")

if not authenticated:
    print("আপনার কার্ড আটকে গেছে 🔒। অনুগ্রহ করে ব্যাংকের সাথে যোগাযোগ করুন।")