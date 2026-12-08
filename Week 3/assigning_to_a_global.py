x = 10
def blah():
    global x
    print("In blahx=",x)
    x=20

print("initially, x=",x)
blah()
print("Post-blah, x =", x)