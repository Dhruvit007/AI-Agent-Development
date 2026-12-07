from model import model


message = [
 {
     "role":"user",
     "content":"My name is Dhruvit"
 }
]

response_1 = model.invoke(message)

message.append({
    "role":"assistant",
    "content":response_1.content
})

message.append({
    "role":"user",
    "content":"What is my name"
})


print(response_1.content)

response_2 = model.invoke(message)

print(response_2.content)