# lst=[35,24,26,28,29]

# for idx,ele in enumerate(lst):
#     print(idx, " : ",ele)


# file=open("demo.txt","a")
# file.write("\nthis is my new line")
# file.close()



# file=open("demo.txt","r")
# contents=file.read()
# print(contents)
# file.close()


# file=open("demo.txt","r")
# count=1
# for line in file:
#     print(count," : ",line)
#     count+=1
# file.close()


# file=open("demo.txt","r")
# print(file.tell())
# contents=file.read(6)
# print(file.tell())
# file.seek(0)
# print(file.tell())
# print(contents)



# words=[]
# with open("demo.txt","r")as f:
#     for line in f.readlines():
#         for word in line.split():
#             words.append(word)


# print(words)



with open("demo.jpg","rb") as file:
    content=file.read(500)

    with open("demo1.jpg","wb") as file:
        file.write(content)

