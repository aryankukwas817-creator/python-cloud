#set.default function provides the key value data if not available in variable
user={"name":"ravi"}
print(user.setdefault("name","unknown"))
print(user.setdefault("city","nagpur"))
print(user)