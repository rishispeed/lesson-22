country_codes={"sweden":'0046',
              "India":'0091',
              "Australia":'0025',
              }

print("the country code for sweden is -")
print(country_codes.get("sweden"))
print("the country code for india is -")
print(country_codes.get("India"))
print("the country code for iceland is -")
print(country_codes.get("iceland","not found"))
