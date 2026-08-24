import json

def write_to_json(filepath: str, content):
    if hasattr(content, 'model_dump'):
        with open(filepath, "w") as f:
                json.dump(content.model_dump(), f, indent=2)
    
    elif isinstance(content, list):
        serialized_content = [item for item in content]
        with open(filepath, "w") as f:
                    json.dump(serialized_content, f, indent=2)
    else:
        with open(filepath, "w") as f:
            json.dump(content, f, indent=2)
        
        
def read_from_json(filepath: str) -> str:
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)