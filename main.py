from pydantic import ValidationError
import extractor
import model

user_data = input("Enter your resume text in a paragraph format: ")

# Raw text se dictionary banayein
data = extractor.parse_resume(user_data)
print("EXTRACTED DATA:", data)


try:
    # Pydantic model se data validate karein aur JSON print karein
    validated_profile = model.ParsedProfile(**data)
    print("\n✅ Validated Clean JSON:")
    print(validated_profile.model_dump_json(indent=4))

except ValidationError as e:
    print("\n❌ Validation Errors Found:")
    for err in e.errors():
        field = err["loc"][0]
        message = err["msg"]
        print(f"- {field}: {message}")
