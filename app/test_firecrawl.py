from tools.web_reader import CompanyWebReader

reader = CompanyWebReader()

url = "https://www.ril.com/"

content = reader.read_website(url)

print("\nWEBSITE CONTENT:\n")
print(content[:3000])

if content:
    print("\nFIRECRAWL SUCCESS!")
else:
    print("\nNo content extracted.")