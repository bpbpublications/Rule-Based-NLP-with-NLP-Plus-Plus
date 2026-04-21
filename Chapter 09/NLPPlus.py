import NLPPlus 
import json 
 
NLPPlus.set_analyzers_folder("your path to analyzers folder") 
text = "My phone number is 123-456-7890. Call me  
                at (123) 456-7890 or 123.456.7890." 
results = NLPPlus.engine.analyze(text,"Telephone Numbers") 
json_obj = json.loads(results.output_json) 
 
for telephone in json_obj["telephones"]["telephone"]: 
    print(f"Telephone: {telephone}") 