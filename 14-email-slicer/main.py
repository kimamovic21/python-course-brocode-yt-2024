email = input("Enter your email: ").strip()

if "@" in email and email.count("@") == 1:
    at_index = email.find("@")

    username = email[:at_index]

    domain = email[at_index + 1 :]

    if username and domain:
        print(f"\n✅ Email Analysis:")
        print(f"   Username: {username}")
        print(f"   Domain: {domain}")

        if domain.endswith(".com"):
            print(f"   Type: Commercial")
        elif domain.endswith(".edu"):
            print(f"   Type: Educational")
        elif domain.endswith(".gov"):
            print(f"   Type: Government")
        elif domain.endswith(".org"):
            print(f"   Type: Organization")
    else:
        print("❌ Invalid email format - missing username or domain!")
else:
    print("❌ Invalid email format - email must contain exactly one @ symbol!")
