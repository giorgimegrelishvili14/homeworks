# დავალება 4.1

text = (input("შეიყვანეთ ტექსტი"))

encoded_text =text.encode()

print(encoded_text)


# დავალება 4.2

st = input("ჩაწერეთ ტექსტი")

st=st.strip()
st=st.lower()
st = st + " Python"
if "python" in st :
    st = st.replace("python", "Python")

print(st)


# დავალება 4.3

text = input("ჩაწერე ტექსტი")
print(text[:len(text)//2])


# დავალება 4.4
import re

text = input("ჩაწერე ტექსტი: ")


pattern = r"^(?=.*[a-zA-Z])(?=.*\d)[a-zA-Z\d]+$"

if re.match(pattern, text):
    print("სტრიქონი ვალიდურია!")
else:
    print("სტრიქონი არავალიდურია!")


# დავალება 4.5

text = input("ჩაწერე ტექსტი")
text_in_bytes = text.encode()

print("ბაიტებში: " , text_in_bytes)

decoded_text = text_in_bytes.decode()
print("ბაიტიდან სტრიქონში:" , decoded_text)

