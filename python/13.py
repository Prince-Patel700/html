'''dictionary = [{'science': {"physics","chemistry","bio"},
            "math": {"algebra","geometry","calculus"},
            "literature": {"fiction","poetry","drama"}}]
print(dictionary)
print(dictionary[0]['science'])
print(dictionary[0]['math'])
print(dictionary[0]['literature'])'''

from unicodedata import name


dict1 = [{'name':["prince","raj","mohit","satyam"],
            'age':[19,20,18,19],
            'gender':["male","male","male","male"],
            'location':["delhi","mumbai","bangalore","chennai"],
            'hobbies':["reading","travelling","swimming","gaming"],
            'roll no.':[35,1,3,34]}]
print(dict1)
print(dict1[0]['name'])
print(dict1[0]['age'])
print(dict1[0]['gender'])
print(dict1[0]['location'])
print(dict1[0]['hobbies'])
print(type(dict1))
#print(dict1[0]['name'][0:2])  indexing not working
print(dict1[0]['roll no.'])
print(dict1[0].get('gender')) #using get method
