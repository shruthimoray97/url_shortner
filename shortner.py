import random
import string
def make_code():
    letters = random.choices(string.ascii_letters, k=6)
    return "".join(letters)

links={}

def shorten_url(long_url):
    code=make_code()
    while code in links:
        code=make_code()
    links[code]=long_url
    return code
def ex_url(code):
    if code in links:
        return links[code]
    else:
        return "code not found"

code =shorten_url("https://google.com")
wap=shorten_url("https://www.wattpad.com/home")
print(links)
print(links[code])
print(ex_url(code))
print(ex_url(wap))
print(ex_url('zzzzz'))
ex_url('zzzzz')
